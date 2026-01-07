"""
Resource Finder - Get learning resources and salary information
"""

# Sample resource database - In production, this would connect to external APIs
CAREER_RESOURCES = {
    "Data Scientist": {
        "courses": [
            "Data Science Specialization (Coursera)",
            "Applied Data Science with Python (Coursera)",
            "Complete Data Science Bootcamp (Udemy)",
            "Data Science MicroMasters (edX)"
        ],
        "certifications": [
            "Microsoft Certified: Azure Data Scientist Associate",
            "Google Cloud Professional Data Engineer",
            "AWS Certified Machine Learning - Specialty"
        ],
        "skills": ["Python", "R", "SQL", "Machine Learning", "Statistics", "Data Visualization", "Pandas", "NumPy"]
    },
    "Software Engineer": {
        "courses": [
            "CS50's Introduction to Computer Science (edX)",
            "The Complete Web Developer Course (Udemy)",
            "Software Engineering Essentials (Coursera)",
            "Full Stack Open (University of Helsinki)"
        ],
        "certifications": [
            "AWS Certified Developer - Associate",
            "Microsoft Certified: Azure Developer Associate",
            "Oracle Certified Professional, Java SE Programmer"
        ],
        "skills": ["Python", "Java", "JavaScript", "Algorithms", "Data Structures", "Git", "APIs", "Testing"]
    },
    "Machine Learning Engineer": {
        "courses": [
            "Machine Learning Specialization (Coursera - Andrew Ng)",
            "Deep Learning Specialization (Coursera)",
            "TensorFlow Developer Certificate (Coursera)",
            "Fast.ai Practical Deep Learning"
        ],
        "certifications": [
            "TensorFlow Developer Certificate",
            "AWS Certified Machine Learning - Specialty",
            "Google Cloud Professional Machine Learning Engineer"
        ],
        "skills": ["Python", "TensorFlow", "PyTorch", "Deep Learning", "NLP", "Computer Vision", "MLOps"]
    },
    "DevOps Engineer": {
        "courses": [
            "DevOps Engineering Course (Coursera)",
            "Docker and Kubernetes: The Complete Guide (Udemy)",
            "AWS DevOps Engineer (A Cloud Guru)",
            "CI/CD with Jenkins, Docker and Kubernetes"
        ],
        "certifications": [
            "AWS Certified DevOps Engineer - Professional",
            "Kubernetes Certified Administrator (CKA)",
            "Docker Certified Associate"
        ],
        "skills": ["Docker", "Kubernetes", "CI/CD", "AWS/Azure/GCP", "Terraform", "Ansible", "Linux", "Python"]
    },
    "Frontend Developer": {
        "courses": [
            "The Complete Web Developer Course (Udemy)",
            "React - The Complete Guide (Udemy)",
            "Frontend Masters - Complete Path",
            "Modern JavaScript From The Beginning"
        ],
        "certifications": [
            "Meta Front-End Developer Professional Certificate",
            "AWS Certified Developer - Associate"
        ],
        "skills": ["HTML", "CSS", "JavaScript", "React", "Vue", "TypeScript", "Responsive Design", "Git"]
    },
    "Backend Developer": {
        "courses": [
            "Complete Node.js Developer Course (Udemy)",
            "Python for Backend Development (Coursera)",
            "Spring Framework Master Class (Udemy)",
            "Building Scalable APIs"
        ],
        "certifications": [
            "AWS Certified Developer - Associate",
            "Oracle Certified Professional, Java SE",
            "Microsoft Certified: Azure Developer Associate"
        ],
        "skills": ["Node.js", "Python", "Java", "APIs", "Databases", "Authentication", "Microservices", "Docker"]
    },
    "Full Stack Developer": {
        "courses": [
            "The Complete 2024 Web Development Bootcamp (Udemy)",
            "Full Stack Open (University of Helsinki)",
            "Meta Full-Stack Engineer Professional Certificate",
            "Complete MERN Stack Course"
        ],
        "certifications": [
            "AWS Certified Developer - Associate",
            "Meta Full-Stack Developer Certificate"
        ],
        "skills": ["HTML", "CSS", "JavaScript", "React", "Node.js", "MongoDB", "SQL", "Git", "Docker"]
    },
    "Cybersecurity Engineer": {
        "courses": [
            "Complete Ethical Hacking Bootcamp (Udemy)",
            "Cybersecurity Specialization (Coursera)",
            "Penetration Testing and Ethical Hacking",
            "Network Security Fundamentals"
        ],
        "certifications": [
            "Certified Ethical Hacker (CEH)",
            "CompTIA Security+",
            "CISSP - Certified Information Systems Security Professional"
        ],
        "skills": ["Network Security", "Penetration Testing", "Cryptography", "Linux", "Python", "Firewalls", "SIEM"]
    }
}

SALARY_INFO = {
    "Data Scientist": {
        "entry": "$70,000 - $90,000",
        "mid": "$100,000 - $130,000",
        "senior": "$140,000 - $180,000+"
    },
    "Software Engineer": {
        "entry": "$65,000 - $85,000",
        "mid": "$95,000 - $125,000",
        "senior": "$135,000 - $175,000+"
    },
    "Machine Learning Engineer": {
        "entry": "$80,000 - $100,000",
        "mid": "$110,000 - $150,000",
        "senior": "$160,000 - $200,000+"
    },
    "DevOps Engineer": {
        "entry": "$70,000 - $90,000",
        "mid": "$100,000 - $130,000",
        "senior": "$140,000 - $180,000+"
    },
    "Frontend Developer": {
        "entry": "$60,000 - $80,000",
        "mid": "$85,000 - $115,000",
        "senior": "$120,000 - $160,000+"
    },
    "Backend Developer": {
        "entry": "$65,000 - $85,000",
        "mid": "$90,000 - $120,000",
        "senior": "$130,000 - $170,000+"
    },
    "Full Stack Developer": {
        "entry": "$65,000 - $85,000",
        "mid": "$95,000 - $125,000",
        "senior": "$135,000 - $175,000+"
    },
    "Cybersecurity Engineer": {
        "entry": "$75,000 - $95,000",
        "mid": "$105,000 - $140,000",
        "senior": "$150,000 - $190,000+"
    },
    "Cloud Engineer": {
        "entry": "$70,000 - $90,000",
        "mid": "$100,000 - $135,000",
        "senior": "$145,000 - $185,000+"
    },
    "Mobile Developer": {
        "entry": "$65,000 - $85,000",
        "mid": "$90,000 - $120,000",
        "senior": "$130,000 - $170,000+"
    }
}

def get_learning_resources(career):
    """Get learning resources for a specific career"""
    # Normalize career name
    career_key = career.strip()
    
    # Try exact match first
    if career_key in CAREER_RESOURCES:
        return CAREER_RESOURCES[career_key]
    
    # Try fuzzy matching
    for key in CAREER_RESOURCES:
        if key.lower() in career_key.lower() or career_key.lower() in key.lower():
            return CAREER_RESOURCES[key]
    
    # Default resources
    return {
        "courses": [
            f"{career} Fundamentals (Coursera)",
            f"Complete {career} Bootcamp (Udemy)",
            f"{career} Specialization (edX)"
        ],
        "certifications": [
            f"Professional {career} Certification",
            f"Advanced {career} Certificate"
        ],
        "skills": ["Problem Solving", "Communication", "Technical Skills", "Continuous Learning"]
    }

def get_salary_info(career):
    """Get salary information for a specific career"""
    # Normalize career name
    career_key = career.strip()
    
    # Try exact match first
    if career_key in SALARY_INFO:
        return SALARY_INFO[career_key]
    
    # Try fuzzy matching
    for key in SALARY_INFO:
        if key.lower() in career_key.lower() or career_key.lower() in key.lower():
            return SALARY_INFO[key]
    
    # Default salary info
    return {
        "entry": "$60,000 - $80,000",
        "mid": "$90,000 - $120,000",
        "senior": "$130,000 - $170,000+"
    }
