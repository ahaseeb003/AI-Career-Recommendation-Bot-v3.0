"""
Books Recommender - Curated book recommendations for career development
"""

BOOK_DATABASE = {
    "Data Science": [
        {
            "title": "Python for Data Analysis",
            "author": "Wes McKinney",
            "level": "Beginner to Intermediate",
            "rating": 4.5,
            "description": "The definitive guide to pandas and data analysis in Python. Learn data wrangling, cleaning, and visualization with the creator of pandas."
        },
        {
            "title": "The Data Science Handbook",
            "author": "Carl Shan, Henry Wang, William Chen, Max Song",
            "level": "All Levels",
            "rating": 4.3,
            "description": "Interviews with 25 leading data scientists about their career paths, insights, and advice."
        },
        {
            "title": "Practical Statistics for Data Scientists",
            "author": "Peter Bruce, Andrew Bruce, Peter Gedeck",
            "level": "Intermediate",
            "rating": 4.4,
            "description": "Essential statistical methods explained with Python code examples. Bridge the gap between statistics and data science."
        },
        {
            "title": "Data Science from Scratch",
            "author": "Joel Grus",
            "level": "Beginner to Intermediate",
            "rating": 4.2,
            "description": "Learn data science fundamentals by building from scratch. Understand the principles behind modern data science tools."
        }
    ],
    "Machine Learning": [
        {
            "title": "Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow",
            "author": "Aurélien Géron",
            "level": "Intermediate",
            "rating": 4.7,
            "description": "The most popular ML book with practical examples. Covers classical ML, deep learning, and production deployment."
        },
        {
            "title": "Pattern Recognition and Machine Learning",
            "author": "Christopher Bishop",
            "level": "Advanced",
            "rating": 4.6,
            "description": "Comprehensive mathematical treatment of ML algorithms. The standard textbook for serious ML practitioners."
        },
        {
            "title": "Machine Learning Yearning",
            "author": "Andrew Ng",
            "level": "Intermediate",
            "rating": 4.5,
            "description": "Practical guide to structuring ML projects from the founder of Coursera and former head of Google Brain."
        },
        {
            "title": "Deep Learning",
            "author": "Ian Goodfellow, Yoshua Bengio, Aaron Courville",
            "level": "Advanced",
            "rating": 4.5,
            "description": "The definitive textbook on deep learning from pioneers in the field. Comprehensive and mathematical."
        }
    ],
    "Software Engineering": [
        {
            "title": "Clean Code",
            "author": "Robert C. Martin",
            "level": "All Levels",
            "rating": 4.6,
            "description": "The essential guide to writing maintainable, readable code. Every developer should read this book."
        },
        {
            "title": "Design Patterns: Elements of Reusable Object-Oriented Software",
            "author": "Gang of Four",
            "level": "Intermediate to Advanced",
            "rating": 4.5,
            "description": "The classic book on software design patterns. Fundamental knowledge for every software engineer."
        },
        {
            "title": "The Pragmatic Programmer",
            "author": "David Thomas, Andrew Hunt",
            "level": "All Levels",
            "rating": 4.7,
            "description": "Timeless wisdom on becoming a better programmer. Practical advice that has aged incredibly well."
        },
        {
            "title": "Cracking the Coding Interview",
            "author": "Gayle Laakmann McDowell",
            "level": "Interview Prep",
            "rating": 4.5,
            "description": "The bible of technical interview preparation. 189 programming questions with detailed solutions."
        }
    ],
    "Web Development": [
        {
            "title": "Eloquent JavaScript",
            "author": "Marijn Haverbeke",
            "level": "Beginner to Intermediate",
            "rating": 4.3,
            "description": "Modern introduction to JavaScript programming. Available free online with interactive exercises."
        },
        {
            "title": "You Don't Know JS (Book Series)",
            "author": "Kyle Simpson",
            "level": "Intermediate to Advanced",
            "rating": 4.6,
            "description": "Deep dive into JavaScript mechanics. Understand the language at a fundamental level."
        },
        {
            "title": "CSS Secrets",
            "author": "Lea Verou",
            "level": "Intermediate",
            "rating": 4.5,
            "description": "Advanced CSS techniques and solutions. Learn modern CSS features and creative problem-solving."
        },
        {
            "title": "Learning React",
            "author": "Alex Banks, Eve Porcello",
            "level": "Beginner to Intermediate",
            "rating": 4.3,
            "description": "Modern introduction to React development. Learn hooks, context, and modern React patterns."
        }
    ],
    "DevOps": [
        {
            "title": "The Phoenix Project",
            "author": "Gene Kim, Kevin Behr, George Spafford",
            "level": "All Levels",
            "rating": 4.5,
            "description": "Novel about IT, DevOps, and helping your business win. Entertaining and educational."
        },
        {
            "title": "Site Reliability Engineering",
            "author": "Niall Richard Murphy, Betsy Beyer, Chris Jones, Jennifer Petoff",
            "level": "Intermediate to Advanced",
            "rating": 4.4,
            "description": "How Google runs production systems. Essential reading for SRE and DevOps engineers."
        },
        {
            "title": "Kubernetes in Action",
            "author": "Marko Lukša",
            "level": "Intermediate",
            "rating": 4.5,
            "description": "Comprehensive guide to Kubernetes. Learn container orchestration from basics to advanced."
        },
        {
            "title": "Infrastructure as Code",
            "author": "Kief Morris",
            "level": "Intermediate",
            "rating": 4.3,
            "description": "Managing servers in the cloud. Modern practices for infrastructure automation."
        }
    ],
    "Cybersecurity": [
        {
            "title": "The Web Application Hacker's Handbook",
            "author": "Dafydd Stuttard, Marcus Pinto",
            "level": "Intermediate to Advanced",
            "rating": 4.6,
            "description": "Comprehensive guide to web application security testing. Essential for security professionals."
        },
        {
            "title": "Hacking: The Art of Exploitation",
            "author": "Jon Erickson",
            "level": "Intermediate",
            "rating": 4.4,
            "description": "Learn security from the ground up. Understand how attacks work at a fundamental level."
        },
        {
            "title": "The Code Book",
            "author": "Simon Singh",
            "level": "Beginner",
            "rating": 4.5,
            "description": "History and science of cryptography. Accessible introduction to encryption and codebreaking."
        },
        {
            "title": "Practical Malware Analysis",
            "author": "Michael Sikorski, Andrew Honig",
            "level": "Advanced",
            "rating": 4.5,
            "description": "Hands-on guide to malware analysis. Learn reverse engineering and malware dissection."
        }
    ],
    "Cloud Computing": [
        {
            "title": "Cloud Native Patterns",
            "author": "Cornelia Davis",
            "level": "Intermediate",
            "rating": 4.4,
            "description": "Design patterns for cloud-native applications. Learn scalable, resilient architecture."
        },
        {
            "title": "AWS Certified Solutions Architect Official Study Guide",
            "author": "Joe Baron, Hisham Baz, Tim Bixler",
            "level": "Intermediate",
            "rating": 4.3,
            "description": "Comprehensive AWS preparation guide. Essential for cloud certification and practical AWS use."
        },
        {
            "title": "Designing Data-Intensive Applications",
            "author": "Martin Kleppmann",
            "level": "Advanced",
            "rating": 4.8,
            "description": "The masterpiece on modern data systems. Understand databases, streaming, and distributed systems."
        },
        {
            "title": "Terraform: Up & Running",
            "author": "Yevgeniy Brikman",
            "level": "Intermediate",
            "rating": 4.5,
            "description": "Infrastructure as code with Terraform. Practical guide to multi-cloud infrastructure."
        }
    ],
    "AI & Deep Learning": [
        {
            "title": "Deep Learning with Python",
            "author": "François Chollet",
            "level": "Intermediate",
            "rating": 4.6,
            "description": "Deep learning with Keras from the creator of Keras. Practical and accessible."
        },
        {
            "title": "Artificial Intelligence: A Modern Approach",
            "author": "Stuart Russell, Peter Norvig",
            "level": "Advanced",
            "rating": 4.5,
            "description": "The comprehensive AI textbook. Standard reference for AI courses worldwide."
        },
        {
            "title": "Natural Language Processing with Transformers",
            "author": "Lewis Tunstall, Leandro von Werra, Thomas Wolf",
            "level": "Intermediate to Advanced",
            "rating": 4.5,
            "description": "Building language applications with Hugging Face. Modern NLP with transformers."
        },
        {
            "title": "Generative Deep Learning",
            "author": "David Foster",
            "level": "Advanced",
            "rating": 4.4,
            "description": "Teaching machines to paint, write, compose, and play. Generative AI techniques."
        }
    ],
    "Mobile Development": [
        {
            "title": "iOS Programming: The Big Nerd Ranch Guide",
            "author": "Christian Keur, Aaron Hillegass",
            "level": "Beginner to Intermediate",
            "rating": 4.5,
            "description": "Comprehensive iOS development guide. Learn Swift and iOS SDK from ground up."
        },
        {
            "title": "Android Programming: The Big Nerd Ranch Guide",
            "author": "Bill Phillips, Chris Stewart, Kristin Marsicano",
            "level": "Beginner to Intermediate",
            "rating": 4.4,
            "description": "Hands-on Android development. Learn modern Android app development."
        },
        {
            "title": "Flutter in Action",
            "author": "Eric Windmill",
            "level": "Intermediate",
            "rating": 4.3,
            "description": "Cross-platform mobile development with Flutter. Build beautiful native apps."
        },
        {
            "title": "React Native in Action",
            "author": "Nader Dabit",
            "level": "Intermediate",
            "rating": 4.2,
            "description": "Building mobile apps with React. Leverage JavaScript for native mobile development."
        }
    ],
    "Product Management": [
        {
            "title": "Inspired: How to Create Tech Products Customers Love",
            "author": "Marty Cagan",
            "level": "All Levels",
            "rating": 4.6,
            "description": "The definitive guide to product management. Learn from a Silicon Valley legend."
        },
        {
            "title": "Cracking the PM Interview",
            "author": "Gayle Laakmann McDowell, Jackie Bavaro",
            "level": "Interview Prep",
            "rating": 4.4,
            "description": "How to land a product manager job. Interview questions and career advice."
        },
        {
            "title": "The Lean Product Playbook",
            "author": "Dan Olsen",
            "level": "Intermediate",
            "rating": 4.4,
            "description": "How to innovate with minimum viable products. Practical lean startup methodology."
        },
        {
            "title": "Escaping the Build Trap",
            "author": "Melissa Perri",
            "level": "Intermediate",
            "rating": 4.5,
            "description": "How effective product management creates real value. Build products that matter."
        }
    ],
    "System Design": [
        {
            "title": "Designing Data-Intensive Applications",
            "author": "Martin Kleppmann",
            "level": "Advanced",
            "rating": 4.8,
            "description": "Modern data systems architecture. The best book on distributed systems and databases."
        },
        {
            "title": "System Design Interview",
            "author": "Alex Xu",
            "level": "Intermediate to Advanced",
            "rating": 4.5,
            "description": "Insider's guide to system design interviews. Learn to design scalable systems."
        },
        {
            "title": "Building Microservices",
            "author": "Sam Newman",
            "level": "Intermediate",
            "rating": 4.4,
            "description": "Designing fine-grained systems. Microservices patterns and best practices."
        },
        {
            "title": "Web Scalability for Startup Engineers",
            "author": "Artur Ejsmont",
            "level": "Intermediate",
            "rating": 4.3,
            "description": "Building scalable web applications. Practical guide to web architecture."
        }
    ]
}

def recommend_books(career, max_books=6):
    """
    Get book recommendations for a specific career
    
    Args:
        career: Career field
        max_books: Maximum number of books to return
    
    Returns:
        List of recommended books
    """
    # Normalize career name
    career_normalized = career.strip()
    
    # Try exact match
    if career_normalized in BOOK_DATABASE:
        return BOOK_DATABASE[career_normalized][:max_books]
    
    # Try fuzzy matching
    for key in BOOK_DATABASE:
        if key.lower() in career_normalized.lower() or career_normalized.lower() in key.lower():
            return BOOK_DATABASE[key][:max_books]
    
    # Return general programming books as default
    return [
        {
            "title": "Clean Code",
            "author": "Robert C. Martin",
            "level": "All Levels",
            "rating": 4.6,
            "description": "The essential guide to writing maintainable, readable code."
        },
        {
            "title": "The Pragmatic Programmer",
            "author": "David Thomas, Andrew Hunt",
            "level": "All Levels",
            "rating": 4.7,
            "description": "Timeless wisdom on becoming a better programmer."
        },
        {
            "title": "Code Complete",
            "author": "Steve McConnell",
            "level": "Intermediate",
            "rating": 4.5,
            "description": "A comprehensive handbook of software construction."
        }
    ][:max_books]
