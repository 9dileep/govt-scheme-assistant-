"""
Government Scheme Data
Contains 20+ Indian central and state government schemes
"""

SCHEMES = [
    {
        "id": "pm_kisan",
        "name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
        "category": "Agriculture",
        "description": "Income support of ₹6,000 per year to small and marginal farmer families, provided in three equal installments of ₹2,000 directly into bank accounts.",
        "benefit": "₹6,000/year (₹2,000 × 3 installments)",
        "ministry": "Ministry of Agriculture & Farmers Welfare",
        "tags": ["Farmers", "Agriculture", "Cash Transfer"],
        "eligibility_criteria": [
            "Small and marginal farmer families",
            "Land holding up to 2 hectares",
            "Valid Aadhaar card required",
            "Bank account linked to Aadhaar"
        ],
        "eligibility": {
            "occupation": ["Farmer"],
            "max_income": 200000
        },
        "documents": ["Aadhaar card", "Land records", "Bank passbook", "Mobile number"],
        "apply_url": "https://pmkisan.gov.in"
    },
    {
        "id": "pm_mudra",
        "name": "Pradhan Mantri MUDRA Yojana",
        "category": "Business & Entrepreneurship",
        "description": "Provides loans up to ₹10 lakh to non-corporate, non-farm small/micro enterprises through three categories: Shishu (up to ₹50K), Kishore (₹50K–5L), Tarun (₹5L–10L).",
        "benefit": "Collateral-free loans up to ₹10 lakh",
        "ministry": "Ministry of Finance",
        "tags": ["Entrepreneurs", "Youth", "Self-employed", "Loan"],
        "eligibility_criteria": [
            "Non-farm small/micro enterprise",
            "Manufacturing, trading, or services sector",
            "No default with any bank/financial institution"
        ],
        "eligibility": {
            "occupation": ["Self-employed", "Unemployed"],
            "min_age": 18
        },
        "documents": ["Identity proof", "Address proof", "Business plan", "Bank statement"],
        "apply_url": "https://mudra.org.in"
    },
    {
        "id": "ayushman_bharat",
        "name": "Ayushman Bharat – PM Jan Arogya Yojana (PMJAY)",
        "category": "Health",
        "description": "Health cover of ₹5 lakh per family per year for secondary and tertiary care hospitalization, covering about 50 crore beneficiaries.",
        "benefit": "₹5 lakh/year health insurance coverage",
        "ministry": "Ministry of Health & Family Welfare",
        "tags": ["Health", "Insurance", "Poor", "Women", "Farmers"],
        "eligibility_criteria": [
            "SECC 2011 database listed families",
            "Deprivation and occupational criteria",
            "Rural deprived and urban occupational categories"
        ],
        "eligibility": {
            "max_income": 300000,
            "categories": ["SC", "ST", "OBC", "EWS"]
        },
        "documents": ["Aadhaar card", "Ration card", "PMJAY e-card"],
        "apply_url": "https://pmjay.gov.in"
    },
    {
        "id": "nsp",
        "name": "National Scholarship Portal (NSP) Schemes",
        "category": "Education",
        "description": "Umbrella platform for multiple central scholarships for SC, ST, OBC, minority and merit-based students from pre-matric to post-doctorate levels.",
        "benefit": "₹500–₹20,000/month depending on level",
        "ministry": "Ministry of Education",
        "tags": ["Students", "Education", "SC", "ST", "OBC", "Minority"],
        "eligibility_criteria": [
            "Indian students enrolled in recognized institutions",
            "Income criteria: family income < ₹2.5 lakh/year (most schemes)",
            "Minimum 50–60% marks in previous exam",
            "Not availing any other scholarship"
        ],
        "eligibility": {
            "occupation": ["Student"],
            "max_income": 250000,
            "max_age": 35
        },
        "documents": ["Aadhaar", "Mark sheets", "Income certificate", "Caste certificate", "Bank account"],
        "apply_url": "https://scholarships.gov.in"
    },
    {
        "id": "pmay_g",
        "name": "PM Awas Yojana – Gramin (PMAY-G)",
        "category": "Housing",
        "description": "Provides financial assistance to homeless and kutcha/dilapidated house-dwelling families in rural areas to construct pucca houses with basic amenities.",
        "benefit": "₹1.2 lakh (plains) / ₹1.3 lakh (hilly areas)",
        "ministry": "Ministry of Rural Development",
        "tags": ["Farmers", "Poor", "Housing", "Rural"],
        "eligibility_criteria": [
            "BPL families in rural areas",
            "Homeless or living in kutcha/dilapidated houses",
            "SECC 2011 listed",
            "Not availed any housing scheme benefit before"
        ],
        "eligibility": {
            "max_income": 150000,
            "categories": ["SC", "ST", "OBC", "EWS"]
        },
        "documents": ["Aadhaar", "BPL certificate", "Land documents", "Bank account"],
        "apply_url": "https://pmayg.nic.in"
    },
    {
        "id": "sukanya_samriddhi",
        "name": "Sukanya Samriddhi Yojana",
        "category": "Women & Girls",
        "description": "Small savings scheme for the girl child. Deposits earn higher interest rate and are eligible for tax deduction. Matures when the girl turns 21.",
        "benefit": "High interest rate (8.2% p.a.) + tax benefits",
        "ministry": "Ministry of Finance",
        "tags": ["Women", "Girls", "Savings", "Education"],
        "eligibility_criteria": [
            "Account opened for girl child below 10 years",
            "Maximum 2 accounts per family",
            "Minimum deposit ₹250/year, maximum ₹1.5 lakh/year"
        ],
        "eligibility": {
            "gender": ["Female"],
            "max_age": 10
        },
        "documents": ["Birth certificate of girl", "Parents' Aadhaar & PAN", "Address proof"],
        "apply_url": "https://www.indiapost.gov.in"
    },
    {
        "id": "ujjwala",
        "name": "Pradhan Mantri Ujjwala Yojana (PMUY)",
        "category": "Energy & Environment",
        "description": "Provides free LPG connections to women from BPL households to replace unclean cooking fuels (wood, dung cakes) with clean LPG.",
        "benefit": "Free LPG connection + first refill + hotplate",
        "ministry": "Ministry of Petroleum & Natural Gas",
        "tags": ["Women", "Poor", "Rural", "BPL"],
        "eligibility_criteria": [
            "Adult woman member of BPL household",
            "Not having LPG connection in the household",
            "Name in SECC-2011 list or similar",
            "Bank account required"
        ],
        "eligibility": {
            "gender": ["Female"],
            "max_income": 200000,
            "categories": ["SC", "ST", "OBC", "EWS"]
        },
        "documents": ["Aadhaar", "BPL ration card", "Bank account", "Address proof"],
        "apply_url": "https://pmuy.gov.in"
    },
    {
        "id": "kcc",
        "name": "Kisan Credit Card (KCC)",
        "category": "Agriculture",
        "description": "Provides farmers with timely and adequate credit through a simplified procedure for their agricultural and allied needs at subsidized interest rates.",
        "benefit": "Credit up to ₹3 lakh at 4% interest rate",
        "ministry": "Ministry of Agriculture & Farmers Welfare",
        "tags": ["Farmers", "Agriculture", "Credit", "Loan"],
        "eligibility_criteria": [
            "Farmers engaged in cultivation of crops",
            "Tenant farmers, oral lessees and share croppers",
            "Self Help Groups and Joint Liability Groups of farmers"
        ],
        "eligibility": {
            "occupation": ["Farmer"]
        },
        "documents": ["Aadhaar", "Land records", "Bank account", "Passport photo"],
        "apply_url": "https://www.nabard.org"
    },
    {
        "id": "pm_suraksha_bima",
        "name": "Pradhan Mantri Suraksha Bima Yojana (PMSBY)",
        "category": "Insurance",
        "description": "Accidental insurance scheme offering ₹2 lakh coverage for death/total disability and ₹1 lakh for partial disability at just ₹20/year premium.",
        "benefit": "₹2 lakh accidental coverage at ₹20/year",
        "ministry": "Ministry of Finance",
        "tags": ["Insurance", "Farmers", "Poor", "Youth"],
        "eligibility_criteria": [
            "Age 18–70 years",
            "Savings bank account",
            "Aadhaar as primary KYC"
        ],
        "eligibility": {
            "min_age": 18,
            "max_age": 70
        },
        "documents": ["Aadhaar", "Bank account"],
        "apply_url": "https://jansuraksha.gov.in"
    },
    {
        "id": "pm_jeevan_jyoti",
        "name": "Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)",
        "category": "Insurance",
        "description": "Life insurance scheme offering ₹2 lakh coverage for death due to any reason at ₹436/year premium.",
        "benefit": "₹2 lakh life insurance at ₹436/year",
        "ministry": "Ministry of Finance",
        "tags": ["Insurance", "Life Insurance", "Poor"],
        "eligibility_criteria": [
            "Age 18–50 years",
            "Savings bank account",
            "Consent to auto-debit"
        ],
        "eligibility": {
            "min_age": 18,
            "max_age": 50
        },
        "documents": ["Aadhaar", "Bank account"],
        "apply_url": "https://jansuraksha.gov.in"
    },
    {
        "id": "atal_pension",
        "name": "Atal Pension Yojana (APY)",
        "category": "Pension & Social Security",
        "description": "Government-backed pension scheme for unorganized sector workers ensuring fixed pension of ₹1,000–₹5,000/month after age 60.",
        "benefit": "₹1,000–₹5,000/month pension after 60",
        "ministry": "Ministry of Finance",
        "tags": ["Farmers", "Self-employed", "Pension", "Retirement"],
        "eligibility_criteria": [
            "Age 18–40 years",
            "Not an income tax payer",
            "Bank account with mobile number"
        ],
        "eligibility": {
            "min_age": 18,
            "max_age": 40,
            "occupation": ["Farmer", "Self-employed", "Unemployed"]
        },
        "documents": ["Aadhaar", "Bank account", "Mobile number"],
        "apply_url": "https://npscra.nsdl.co.in"
    },
    {
        "id": "stand_up_india",
        "name": "Stand-Up India",
        "category": "Business & Entrepreneurship",
        "description": "Facilitates bank loans between ₹10 lakh to ₹1 crore to SC/ST borrowers and women entrepreneurs for setting up greenfield enterprises.",
        "benefit": "₹10 lakh to ₹1 crore bank loan",
        "ministry": "Ministry of Finance",
        "tags": ["Women", "SC", "ST", "Entrepreneurs", "Loan"],
        "eligibility_criteria": [
            "SC/ST or woman entrepreneur",
            "Age above 18 years",
            "Setting up greenfield enterprise",
            "Not defaulter to any bank/financial institution"
        ],
        "eligibility": {
            "min_age": 18,
            "gender_special": ["Female"],
            "categories_special": ["SC", "ST"]
        },
        "documents": ["Identity proof", "Address proof", "Business plan", "Caste certificate (if applicable)"],
        "apply_url": "https://www.standupmitra.in"
    },
    {
        "id": "nrega",
        "name": "MGNREGA (Mahatma Gandhi National Rural Employment Guarantee Act)",
        "category": "Employment",
        "description": "Guarantees 100 days of wage employment per year to rural households willing to do unskilled manual work at minimum wage.",
        "benefit": "100 days/year guaranteed employment + wages",
        "ministry": "Ministry of Rural Development",
        "tags": ["Farmers", "Rural", "Employment", "Poor"],
        "eligibility_criteria": [
            "Adult member of rural household",
            "Willing to do unskilled manual work",
            "Apply to local Gram Panchayat"
        ],
        "eligibility": {
            "occupation": ["Farmer", "Unemployed"],
            "min_age": 18
        },
        "documents": ["Job card (from Gram Panchayat)", "Aadhaar", "Bank account"],
        "apply_url": "https://nrega.nic.in"
    },
    {
        "id": "pm_skill",
        "name": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY)",
        "category": "Skill Development",
        "description": "Free skill training programs for youth with certification, recognition of prior learning (RPL), and monetary reward upon certification.",
        "benefit": "Free certified skill training + ₹500–₹2,000 reward",
        "ministry": "Ministry of Skill Development & Entrepreneurship",
        "tags": ["Youth", "Students", "Employment", "Training"],
        "eligibility_criteria": [
            "Age 15–45 years",
            "Indian citizen",
            "School/college dropout or unemployed youth"
        ],
        "eligibility": {
            "min_age": 15,
            "max_age": 45,
            "occupation": ["Student", "Unemployed"]
        },
        "documents": ["Aadhaar", "Age proof", "Educational certificates"],
        "apply_url": "https://pmkvyofficial.org"
    },
    {
        "id": "pm_garib_kalyan",
        "name": "PM Garib Kalyan Anna Yojana (PMGKAY)",
        "category": "Food & Nutrition",
        "description": "Provides free food grains (5 kg/person/month) to NFSA beneficiaries — covers about 81 crore people across India.",
        "benefit": "5 kg free food grains per person/month",
        "ministry": "Ministry of Consumer Affairs, Food & Public Distribution",
        "tags": ["Poor", "BPL", "Food", "Farmers", "Rural"],
        "eligibility_criteria": [
            "NFSA (National Food Security Act) beneficiary",
            "Ration card holder (Antyodaya/PHH)",
            "Registered under state PDS"
        ],
        "eligibility": {
            "max_income": 200000
        },
        "documents": ["Ration card", "Aadhaar"],
        "apply_url": "https://dfpd.gov.in"
    },
    {
        "id": "beti_bachao",
        "name": "Beti Bachao Beti Padhao (BBBP)",
        "category": "Women & Girls",
        "description": "Addresses declining child sex ratio and empowerment of girls through awareness, education, and welfare programs targeted at girl children.",
        "benefit": "Awareness programs + educational support for girls",
        "ministry": "Ministry of Women and Child Development",
        "tags": ["Women", "Girls", "Education"],
        "eligibility_criteria": [
            "Girl child in target districts",
            "Focused on districts with low CSR",
            "Works through convergence with Sukanya Samriddhi and other schemes"
        ],
        "eligibility": {
            "gender": ["Female"],
            "max_age": 18
        },
        "documents": ["Birth certificate", "Aadhaar"],
        "apply_url": "https://wcd.nic.in"
    },
    {
        "id": "pm_awas_urban",
        "name": "PM Awas Yojana – Urban (PMAY-U)",
        "category": "Housing",
        "description": "Housing for All mission targeting urban poor through interest subsidy, affordable housing, and slum rehabilitation. Subsidy up to ₹2.67 lakh on home loans.",
        "benefit": "Interest subsidy up to ₹2.67 lakh on home loan",
        "ministry": "Ministry of Housing and Urban Affairs",
        "tags": ["Urban", "Housing", "Poor", "Women"],
        "eligibility_criteria": [
            "Economically Weaker Section (EWS): income < ₹3 lakh",
            "Lower Income Group (LIG): income ₹3–6 lakh",
            "Middle Income Group I (MIG-I): income ₹6–12 lakh",
            "No pucca house in family in India"
        ],
        "eligibility": {
            "max_income": 1800000
        },
        "documents": ["Aadhaar", "Income certificate", "Property documents", "Bank account"],
        "apply_url": "https://pmaymis.gov.in"
    },
    {
        "id": "senior_citizen_pension",
        "name": "Indira Gandhi National Old Age Pension Scheme (IGNOAPS)",
        "category": "Pension & Social Security",
        "description": "Monthly pension of ₹200–₹500 to destitute senior citizens aged 60 years and above who belong to BPL households.",
        "benefit": "₹200–₹500/month pension",
        "ministry": "Ministry of Rural Development",
        "tags": ["Senior Citizens", "Pension", "BPL", "Rural"],
        "eligibility_criteria": [
            "Age 60 years and above",
            "BPL household",
            "No regular income or financial support from family"
        ],
        "eligibility": {
            "min_age": 60,
            "max_income": 100000
        },
        "documents": ["Aadhaar", "Age proof", "BPL certificate", "Bank account"],
        "apply_url": "https://nsap.nic.in"
    },
    {
        "id": "startup_india",
        "name": "Startup India Scheme",
        "category": "Business & Entrepreneurship",
        "description": "Supports startups with tax exemptions, funding support, simplified regulations, and access to government tenders to foster innovation and entrepreneurship.",
        "benefit": "Tax exemptions + funding + easier compliance",
        "ministry": "Department for Promotion of Industry and Internal Trade",
        "tags": ["Youth", "Entrepreneurs", "Startup", "Technology"],
        "eligibility_criteria": [
            "Entity incorporated < 10 years",
            "Annual turnover < ₹100 crore",
            "Working towards innovation/development of product or service",
            "Not formed by splitting existing businesses"
        ],
        "eligibility": {
            "occupation": ["Self-employed"],
            "min_age": 18
        },
        "documents": ["Certificate of incorporation", "Business plan", "PAN card"],
        "apply_url": "https://startupindia.gov.in"
    },
    {
        "id": "drip",
        "name": "Digital Rural India Programme (DigiGaon)",
        "category": "Digital & Technology",
        "description": "Provides digital literacy, internet connectivity, and digital financial services training to rural citizens for better access to e-governance.",
        "benefit": "Free digital literacy training + internet access",
        "ministry": "Ministry of Electronics & IT",
        "tags": ["Rural", "Youth", "Digital", "Farmers"],
        "eligibility_criteria": [
            "Rural residents",
            "No formal digital literacy education",
            "Age 14–60 years preferred"
        ],
        "eligibility": {
            "min_age": 14,
            "max_age": 60
        },
        "documents": ["Aadhaar", "Age proof"],
        "apply_url": "https://pmgdisha.in"
    }
]
