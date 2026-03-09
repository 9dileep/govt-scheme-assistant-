"""
RAG (Retrieval-Augmented Generation) Engine
Combines semantic search over scheme embeddings + LLM response generation
"""

import os
import json
from typing import List, Dict, Optional
from utils.scheme_data import SCHEMES


class RAGEngine:
    """
    RAG pipeline for Government Scheme Assistant.

    Retrieval:  Sentence Transformers → FAISS / ChromaDB (with NumPy cosine fallback)
    Generation: OpenAI GPT / Google Gemini / Rule-based fallback (no API key needed)
    """

    def __init__(self):
        self.schemes = SCHEMES
        self._embedder = None
        self._index = None
        self._scheme_texts = self._build_scheme_texts()
        self._embeddings = None
        self._init_embeddings()

    # ─────────────────────────────────────────────
    # Internal: Build searchable text per scheme
    # ─────────────────────────────────────────────
    def _build_scheme_texts(self) -> List[str]:
        texts = []
        for s in self.schemes:
            parts = [
                s["name"],
                s.get("description", ""),
                s.get("category", ""),
                s.get("benefit", ""),
                " ".join(s.get("tags", [])),
                " ".join(s.get("eligibility_criteria", []))
            ]
            texts.append(" ".join(p for p in parts if p))
        return texts

    # ─────────────────────────────────────────────
    # Internal: Initialize embeddings
    # ─────────────────────────────────────────────
    def _init_embeddings(self):
        try:
            from sentence_transformers import SentenceTransformer
            self._embedder = SentenceTransformer("all-MiniLM-L6-v2")
            self._embeddings = self._embedder.encode(
                self._scheme_texts, convert_to_numpy=True, show_progress_bar=False
            )
        except Exception:
            # No sentence_transformers: fall back to TF-IDF-style keyword matching
            self._embedder = None
            self._embeddings = None

    # ─────────────────────────────────────────────
    # Retrieve relevant schemes
    # ─────────────────────────────────────────────
    def retrieve(self, query: str, top_k: int = 3) -> List[Dict]:
        """Return top_k most relevant schemes for a query."""
        if self._embedder is not None and self._embeddings is not None:
            return self._semantic_retrieve(query, top_k)
        else:
            return self._keyword_retrieve(query, top_k)

    def _semantic_retrieve(self, query: str, top_k: int) -> List[Dict]:
        try:
            import numpy as np
            query_emb = self._embedder.encode([query], convert_to_numpy=True)
            # Cosine similarity
            norms_q = np.linalg.norm(query_emb, axis=1, keepdims=True)
            norms_d = np.linalg.norm(self._embeddings, axis=1, keepdims=True)
            sims = (self._embeddings @ query_emb.T) / (norms_d * norms_q + 1e-9)
            sims = sims.flatten()
            top_indices = np.argsort(sims)[::-1][:top_k]
            return [self.schemes[i] for i in top_indices]
        except Exception:
            return self._keyword_retrieve(query, top_k)

    def _keyword_retrieve(self, query: str, top_k: int) -> List[Dict]:
        """Simple keyword overlap scoring as fallback."""
        query_words = set(query.lower().split())
        scored = []
        for i, (scheme, text) in enumerate(zip(self.schemes, self._scheme_texts)):
            text_words = set(text.lower().split())
            score = len(query_words & text_words)
            scored.append((score, i))
        scored.sort(reverse=True)
        return [self.schemes[i] for _, i in scored[:top_k]]

    # ─────────────────────────────────────────────
    # Generate answer from LLM or fallback
    # ─────────────────────────────────────────────
    def generate_answer(
        self,
        query: str,
        schemes: List[Dict],
        user_profile: Optional[Dict] = None
    ) -> str:
        """Generate a helpful answer using LLM (if API key set) or structured fallback."""

        # Try OpenAI first
        openai_key = os.getenv("OPENAI_API_KEY", "")
        if openai_key:
            return self._openai_generate(query, schemes, user_profile, openai_key)

        # Try Gemini
        gemini_key = os.getenv("GEMINI_API_KEY", "")
        if gemini_key:
            return self._gemini_generate(query, schemes, user_profile, gemini_key)

        # Fallback: structured rule-based answer
        return self._rule_based_answer(query, schemes, user_profile)

    def _build_context(self, schemes: List[Dict]) -> str:
        parts = []
        for s in schemes:
            parts.append(
                f"Scheme: {s['name']}\n"
                f"Category: {s['category']}\n"
                f"Description: {s['description']}\n"
                f"Benefit: {s.get('benefit', 'N/A')}\n"
                f"Eligibility: {'; '.join(s.get('eligibility_criteria', []))}\n"
                f"Ministry: {s.get('ministry', 'N/A')}"
            )
        return "\n\n---\n\n".join(parts)

    def _system_prompt(self, user_profile: Optional[Dict]) -> str:
        profile_str = ""
        if user_profile:
            profile_str = (
                f"\nUser Profile: Age={user_profile.get('age')}, "
                f"Gender={user_profile.get('gender')}, "
                f"Category={user_profile.get('category')}, "
                f"Occupation={user_profile.get('occupation')}, "
                f"Income=₹{user_profile.get('annual_income', 0):,}, "
                f"State={user_profile.get('state', 'Not specified')}"
            )
        return (
            "You are a helpful, friendly Government Scheme Assistant for Indian citizens. "
            "Your goal is to explain government welfare schemes clearly and simply. "
            "Provide practical guidance about eligibility, benefits, and how to apply. "
            "Keep answers concise (under 250 words). Use bullet points where helpful. "
            "If the user profile is available, personalize the advice."
            + profile_str
        )

    def _openai_generate(self, query, schemes, user_profile, api_key) -> str:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            context = self._build_context(schemes)
            messages = [
                {"role": "system", "content": self._system_prompt(user_profile)},
                {"role": "user", "content": f"Based on these schemes:\n\n{context}\n\nUser question: {query}"}
            ]
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=400,
                temperature=0.5
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return self._rule_based_answer(query, schemes, user_profile)

    def _gemini_generate(self, query, schemes, user_profile, api_key) -> str:
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-pro")
            context = self._build_context(schemes)
            prompt = (
                f"{self._system_prompt(user_profile)}\n\n"
                f"Based on these schemes:\n\n{context}\n\n"
                f"User question: {query}\n\nAnswer:"
            )
            response = model.generate_content(prompt)
            return response.text.strip()
        except Exception:
            return self._rule_based_answer(query, schemes, user_profile)

    def _rule_based_answer(self, query: str, schemes: List[Dict], user_profile: Optional[Dict]) -> str:
        """Structured fallback response when no LLM API key is configured."""
        if not schemes:
            return (
                "I couldn't find a specific scheme matching your query. "
                "Please try searching with different keywords like 'farmer', 'student', 'health', 'loan', or 'pension'."
            )

        lines = ["Here are the most relevant government schemes I found:\n"]
        for i, scheme in enumerate(schemes, 1):
            lines.append(f"**{i}. {scheme['name']}** ({scheme['category']})")
            lines.append(f"   📋 {scheme['description']}")
            lines.append(f"   💰 **Benefit:** {scheme.get('benefit', 'See official portal')}")
            if scheme.get("eligibility_criteria"):
                lines.append(f"   ✅ **Key Eligibility:** {scheme['eligibility_criteria'][0]}")
            if scheme.get("apply_url"):
                lines.append(f"   🔗 **Apply at:** {scheme['apply_url']}")
            lines.append("")

        if user_profile and user_profile.get("occupation"):
            lines.append(
                f"\n💡 *Based on your profile as a {user_profile['occupation']}, "
                "please check the Eligibility Checker tab for personalized results.*"
            )
        else:
            lines.append("\n💡 *Fill in your profile in the sidebar for personalized eligibility checks.*")

        lines.append("\n⚙️ *Set OPENAI_API_KEY or GEMINI_API_KEY in .env for AI-powered answers.*")
        return "\n".join(lines)
