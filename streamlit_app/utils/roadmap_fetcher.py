"""
Career Roadmap Fetcher - Get structured learning paths
Integration with roadmap.sh and custom roadmaps
"""

def fetch_career_roadmap(career):
    """
    Fetch structured career roadmap
    
    Args:
        career: Career name
    
    Returns:
        Dictionary with roadmap sections and resources
    """
    
    # Roadmap database - In production, this could fetch from roadmap.sh API
    ROADMAPS = {
        "Frontend Developer": {
            "career": "Frontend Developer",
            "description": "Complete roadmap to becoming a modern frontend developer",
            "sections": [
                {
                    "title": "HTML & CSS Fundamentals",
                    "description": "Master the building blocks of web development",
                    "topics": [
                        "HTML5 Semantic Elements",
                        "CSS Flexbox and Grid",
                        "Responsive Design",
                        "CSS Preprocessors (Sass/SCSS)",
                        "CSS Frameworks (Tailwind, Bootstrap)"
                    ],
                    "resources": [
                        {"title": "MDN Web Docs - HTML", "url": "https://developer.mozilla.org/en-US/docs/Web/HTML"},
                        {"title": "CSS Tricks", "url": "https://css-tricks.com/"},
                        {"title": "Flexbox Froggy Game", "url": "https://flexboxfroggy.com/"}
                    ]
                },
                {
                    "title": "JavaScript Mastery",
                    "description": "Learn modern JavaScript (ES6+)",
                    "topics": [
                        "JavaScript Fundamentals",
                        "DOM Manipulation",
                        "Async/Await & Promises",
                        "ES6+ Features",
                        "Fetch API & AJAX"
                    ],
                    "resources": [
                        {"title": "JavaScript.info", "url": "https://javascript.info/"},
                        {"title": "You Don't Know JS", "url": "https://github.com/getify/You-Dont-Know-JS"}
                    ]
                },
                {
                    "title": "React or Vue.js",
                    "description": "Master a modern frontend framework",
                    "topics": [
                        "Component Architecture",
                        "State Management (Redux, Pinia)",
                        "Hooks and Composition API",
                        "Routing",
                        "Testing (Jest, React Testing Library)"
                    ],
                    "resources": [
                        {"title": "Official React Docs", "url": "https://react.dev/"},
                        {"title": "Vue.js Guide", "url": "https://vuejs.org/guide/"}
                    ]
                },
                {
                    "title": "Build Tools & Version Control",
                    "description": "Modern development workflow",
                    "topics": [
                        "Git & GitHub",
                        "npm/yarn Package Management",
                        "Webpack/Vite",
                        "TypeScript",
                        "Code Quality (ESLint, Prettier)"
                    ]
                },
                {
                    "title": "Advanced Topics",
                    "description": "Performance and best practices",
                    "topics": [
                        "Performance Optimization",
                        "Web Accessibility (a11y)",
                        "Progressive Web Apps (PWA)",
                        "Server-Side Rendering (Next.js, Nuxt)",
                        "Testing & CI/CD"
                    ]
                }
            ]
        },
        "Backend Developer": {
            "career": "Backend Developer",
            "description": "Path to becoming a skilled backend developer",
            "sections": [
                {
                    "title": "Programming Language Fundamentals",
                    "description": "Choose and master a backend language",
                    "topics": [
                        "Python, Java, Node.js, or Go",
                        "Data Structures & Algorithms",
                        "Object-Oriented Programming",
                        "Functional Programming Concepts"
                    ]
                },
                {
                    "title": "Databases",
                    "description": "Master data persistence",
                    "topics": [
                        "SQL (PostgreSQL, MySQL)",
                        "NoSQL (MongoDB, Redis)",
                        "Database Design & Normalization",
                        "ORMs and Query Optimization",
                        "Transactions & ACID Properties"
                    ]
                },
                {
                    "title": "APIs & Web Services",
                    "description": "Build robust APIs",
                    "topics": [
                        "RESTful API Design",
                        "GraphQL",
                        "Authentication (JWT, OAuth)",
                        "API Documentation (Swagger/OpenAPI)",
                        "Microservices Architecture"
                    ]
                },
                {
                    "title": "DevOps Basics",
                    "description": "Deploy and maintain applications",
                    "topics": [
                        "Linux/Unix Command Line",
                        "Docker & Containerization",
                        "CI/CD Pipelines",
                        "Cloud Platforms (AWS, Azure, GCP)",
                        "Monitoring & Logging"
                    ]
                }
            ]
        },
        "Data Scientist": {
            "career": "Data Scientist",
            "description": "Journey to becoming a data scientist",
            "sections": [
                {
                    "title": "Mathematics & Statistics",
                    "description": "Build strong mathematical foundation",
                    "topics": [
                        "Linear Algebra",
                        "Calculus",
                        "Probability & Statistics",
                        "Statistical Inference",
                        "Hypothesis Testing"
                    ]
                },
                {
                    "title": "Python for Data Science",
                    "description": "Master Python data science stack",
                    "topics": [
                        "NumPy & Pandas",
                        "Data Cleaning & Preprocessing",
                        "Matplotlib & Seaborn",
                        "Jupyter Notebooks",
                        "Python Best Practices"
                    ]
                },
                {
                    "title": "Machine Learning",
                    "description": "Learn ML algorithms and techniques",
                    "topics": [
                        "Supervised Learning (Regression, Classification)",
                        "Unsupervised Learning (Clustering, PCA)",
                        "Model Evaluation & Validation",
                        "Feature Engineering",
                        "scikit-learn Library"
                    ]
                },
                {
                    "title": "Deep Learning",
                    "description": "Advanced neural networks",
                    "topics": [
                        "Neural Networks Fundamentals",
                        "TensorFlow or PyTorch",
                        "CNNs for Computer Vision",
                        "RNNs for Sequence Data",
                        "Transfer Learning"
                    ]
                }
            ]
        },
        "DevOps Engineer": {
            "career": "DevOps Engineer",
            "description": "Roadmap to DevOps mastery",
            "sections": [
                {
                    "title": "Linux & Scripting",
                    "description": "Master the command line",
                    "topics": [
                        "Linux Administration",
                        "Bash Scripting",
                        "Python/Go for Automation",
                        "Networking Basics",
                        "Security Fundamentals"
                    ]
                },
                {
                    "title": "Containerization",
                    "description": "Docker and container orchestration",
                    "topics": [
                        "Docker Fundamentals",
                        "Docker Compose",
                        "Kubernetes Basics",
                        "Helm Charts",
                        "Container Security"
                    ]
                },
                {
                    "title": "CI/CD Pipelines",
                    "description": "Automate build and deployment",
                    "topics": [
                        "Jenkins, GitLab CI, or GitHub Actions",
                        "Automated Testing",
                        "Infrastructure as Code",
                        "Blue-Green Deployments",
                        "Canary Releases"
                    ]
                },
                {
                    "title": "Cloud & Infrastructure",
                    "description": "Cloud platforms and IaC",
                    "topics": [
                        "AWS/Azure/GCP Services",
                        "Terraform",
                        "Ansible",
                        "Monitoring (Prometheus, Grafana)",
                        "Log Management (ELK Stack)"
                    ]
                }
            ]
        },
        "Machine Learning Engineer": {
            "career": "Machine Learning Engineer",
            "description": "Path to ML engineering",
            "sections": [
                {
                    "title": "Software Engineering Fundamentals",
                    "description": "Build strong coding foundation",
                    "topics": [
                        "Python Advanced Programming",
                        "Data Structures & Algorithms",
                        "Object-Oriented Design",
                        "Testing & Debugging",
                        "Version Control (Git)"
                    ]
                },
                {
                    "title": "ML Frameworks & Tools",
                    "description": "Master ML development tools",
                    "topics": [
                        "TensorFlow & PyTorch",
                        "scikit-learn",
                        "Keras API",
                        "Hugging Face Transformers",
                        "MLflow for Experiment Tracking"
                    ]
                },
                {
                    "title": "MLOps",
                    "description": "Production ML systems",
                    "topics": [
                        "Model Deployment",
                        "Docker & Kubernetes",
                        "CI/CD for ML",
                        "Model Monitoring",
                        "A/B Testing"
                    ]
                },
                {
                    "title": "Specialized Areas",
                    "description": "Deep dive into ML domains",
                    "topics": [
                        "Natural Language Processing",
                        "Computer Vision",
                        "Recommendation Systems",
                        "Time Series Forecasting",
                        "Reinforcement Learning"
                    ]
                }
            ]
        }
    }
    
    # Normalize career name
    career_normalized = career.strip()
    
    # Try exact match
    if career_normalized in ROADMAPS:
        return ROADMAPS[career_normalized]
    
    # Try fuzzy match
    for key in ROADMAPS:
        if key.lower() in career_normalized.lower() or career_normalized.lower() in key.lower():
            return ROADMAPS[key]
    
    # Return generic roadmap if no match
    return {
        "career": career,
        "description": f"Learning path for {career}",
        "sections": [
            {
                "title": "Fundamentals",
                "description": "Build strong foundation",
                "topics": [
                    f"Core {career} concepts",
                    "Industry best practices",
                    "Essential tools and technologies"
                ]
            },
            {
                "title": "Intermediate Skills",
                "description": "Develop practical experience",
                "topics": [
                    "Real-world projects",
                    "Advanced techniques",
                    "Problem-solving skills"
                ]
            },
            {
                "title": "Advanced Topics",
                "description": "Master the field",
                "topics": [
                    "Specialized knowledge",
                    "Leadership skills",
                    "Industry trends"
                ]
            }
        ]
    }
