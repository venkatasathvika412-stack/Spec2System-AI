
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Spec2System AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class IdeaRequest(BaseModel):
    idea: str


PROJECT_TEMPLATES = {
    "shopping": {
        "project_name": "E-Commerce Management System",
        "functional_requirements": [
            "User registration and login",
            "User profile management",
            "Product browsing and search",
            "Shopping cart management",
            "Online payment processing",
            "Order tracking and order history",
            "Admin product and inventory management"
        ],
        "non_functional_requirements": [
            "Secure payment processing",
            "Responsive user interface",
            "Fast product search",
            "Scalable architecture",
            "Reliable data storage"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API",
            "payments": "Payment Gateway"
        },
        "database_schema": [
            {"table": "users", "fields": ["id", "name", "email", "password"]},
            {"table": "products", "fields": ["id", "name", "price", "stock"]},
            {"table": "cart_items", "fields": ["id", "user_id", "product_id", "quantity"]},
            {"table": "orders", "fields": ["id", "user_id", "total", "status"]},
            {"table": "payments", "fields": ["id", "order_id", "amount", "payment_status"]}
        ],
        "api_specifications": [
            {"method": "POST", "endpoint": "/api/register", "purpose": "Register a user"},
            {"method": "GET", "endpoint": "/api/products", "purpose": "View products"},
            {"method": "POST", "endpoint": "/api/cart", "purpose": "Add an item to cart"},
            {"method": "POST", "endpoint": "/api/orders", "purpose": "Place an order"},
            {"method": "GET", "endpoint": "/api/orders/{id}", "purpose": "Track an order"}
        ],
        "architecture": [
            "React frontend handles user interactions",
            "FastAPI backend processes business logic",
            "PostgreSQL stores users, products and orders",
            "Payment gateway handles transactions"
        ],
        "development_roadmap": [
            "Phase 1: Design the user interface",
            "Phase 2: Develop backend APIs",
            "Phase 3: Create database tables",
            "Phase 4: Integrate cart and payment features",
            "Phase 5: Test and deploy the application"
        ]
    },

    "learning": {
        "project_name": "Online Learning Management System",
        "functional_requirements": [
            "Student and instructor registration",
            "User profile management",
            "Course creation and management",
            "Online lessons and learning materials",
            "Student enrolment in courses",
            "Online tests and assessments",
            "Student progress tracking",
            "Results and performance reports"
        ],
        "non_functional_requirements": [
            "Secure user authentication",
            "Responsive learning interface",
            "Reliable course content delivery",
            "Scalable database",
            "Good application performance"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API",
            "content": "Cloud File Storage"
        },
        "database_schema": [
            {"table": "students", "fields": ["id", "name", "email", "password"]},
            {"table": "instructors", "fields": ["id", "name", "email"]},
            {"table": "courses", "fields": ["id", "title", "description", "instructor_id"]},
            {"table": "lessons", "fields": ["id", "course_id", "title", "content"]},
            {"table": "enrolments", "fields": ["id", "student_id", "course_id"]},
            {"table": "results", "fields": ["id", "student_id", "assessment_id", "score"]}
        ],
        "api_specifications": [
            {"method": "POST", "endpoint": "/api/register", "purpose": "Register a student"},
            {"method": "GET", "endpoint": "/api/courses", "purpose": "View available courses"},
            {"method": "POST", "endpoint": "/api/enrolments", "purpose": "Enrol in a course"},
            {"method": "GET", "endpoint": "/api/lessons/{id}", "purpose": "Access a lesson"},
            {"method": "GET", "endpoint": "/api/results", "purpose": "View assessment results"}
        ],
        "architecture": [
            "React frontend provides the learning interface",
            "FastAPI manages courses, users and assessments",
            "PostgreSQL stores learning data",
            "File storage holds learning materials"
        ],
        "development_roadmap": [
            "Phase 1: Design student and instructor dashboards",
            "Phase 2: Implement registration and login",
            "Phase 3: Build course and lesson management",
            "Phase 4: Add assessments and progress tracking",
            "Phase 5: Test and deploy the platform"
        ]
    },

    "hospital": {
        "project_name": "Hospital Management System",
        "functional_requirements": [
            "Patient registration and profiles",
            "Doctor profile management",
            "Appointment booking",
            "Appointment scheduling",
            "Patient medical records",
            "Prescription management",
            "Billing and payment records",
            "Admin dashboard"
        ],
        "non_functional_requirements": [
            "Protection of patient information",
            "Role-based access control",
            "Reliable data storage",
            "Responsive interface",
            "System availability"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API",
            "authentication": "Secure Role-Based Authentication"
        },
        "database_schema": [
            {"table": "patients", "fields": ["id", "name", "age", "contact"]},
            {"table": "doctors", "fields": ["id", "name", "specialization"]},
            {"table": "appointments", "fields": ["id", "patient_id", "doctor_id", "date", "status"]},
            {"table": "medical_records", "fields": ["id", "patient_id", "record_details"]},
            {"table": "prescriptions", "fields": ["id", "patient_id", "doctor_id", "medicines"]},
            {"table": "bills", "fields": ["id", "patient_id", "amount", "status"]}
        ],
        "api_specifications": [
            {"method": "POST", "endpoint": "/api/patients", "purpose": "Register a patient"},
            {"method": "GET", "endpoint": "/api/doctors", "purpose": "View doctors"},
            {"method": "POST", "endpoint": "/api/appointments", "purpose": "Book an appointment"},
            {"method": "GET", "endpoint": "/api/medical-records/{id}", "purpose": "View patient records"},
            {"method": "POST", "endpoint": "/api/bills", "purpose": "Create a bill"}
        ],
        "architecture": [
            "React provides patient, doctor and admin interfaces",
            "FastAPI handles hospital operations",
            "PostgreSQL stores hospital records",
            "Role-based access controls data access"
        ],
        "development_roadmap": [
            "Phase 1: Design dashboards",
            "Phase 2: Implement patient and doctor management",
            "Phase 3: Develop appointment booking",
            "Phase 4: Add medical records and billing",
            "Phase 5: Test security and application workflows"
        ]
    },

    "job": {
        "project_name": "Job Portal and Recruitment System",
        "functional_requirements": [
            "Job seeker registration and login",
            "Recruiter registration",
            "Job posting and management",
            "Job search and filtering",
            "Resume upload",
            "Job application submission",
            "Application status tracking",
            "Recruiter dashboard"
        ],
        "non_functional_requirements": [
            "Secure user information",
            "Fast job search",
            "Responsive interface",
            "Scalable architecture",
            "Reliable file storage"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API",
            "file_storage": "Cloud File Storage"
        },
        "database_schema": [
            {"table": "users", "fields": ["id", "name", "email", "role"]},
            {"table": "recruiters", "fields": ["id", "company_name", "user_id"]},
            {"table": "jobs", "fields": ["id", "title", "description", "company_id", "location"]},
            {"table": "resumes", "fields": ["id", "user_id", "file_url"]},
            {"table": "applications", "fields": ["id", "job_id", "user_id", "status"]}
        ],
        "api_specifications": [
            {"method": "POST", "endpoint": "/api/register", "purpose": "Register a user"},
            {"method": "POST", "endpoint": "/api/jobs", "purpose": "Create a job posting"},
            {"method": "GET", "endpoint": "/api/jobs", "purpose": "Search available jobs"},
            {"method": "POST", "endpoint": "/api/applications", "purpose": "Apply for a job"},
            {"method": "GET", "endpoint": "/api/applications", "purpose": "Track applications"}
        ],
        "architecture": [
            "React provides job seeker and recruiter dashboards",
            "FastAPI manages recruitment operations",
            "PostgreSQL stores jobs and applications",
            "File storage manages uploaded resumes"
        ],
        "development_roadmap": [
            "Phase 1: Design user dashboards",
            "Phase 2: Implement authentication",
            "Phase 3: Develop job posting and search",
            "Phase 4: Add applications and resume uploads",
            "Phase 5: Test and deploy the portal"
        ]
    },

    "food": {
        "project_name": "Online Food Delivery System",
        "functional_requirements": [
            "Customer registration and login",
            "Restaurant registration",
            "Restaurant and menu browsing",
            "Food search and filtering",
            "Shopping cart management",
            "Order placement",
            "Payment management",
            "Order status tracking"
        ],
        "non_functional_requirements": [
            "Secure payment processing",
            "Responsive interface",
            "Fast menu loading",
            "Reliable order management",
            "Scalable architecture"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API",
            "payments": "Payment Gateway"
        },
        "database_schema": [
            {"table": "customers", "fields": ["id", "name", "email", "phone"]},
            {"table": "restaurants", "fields": ["id", "name", "address"]},
            {"table": "menu_items", "fields": ["id", "restaurant_id", "name", "price"]},
            {"table": "orders", "fields": ["id", "customer_id", "total", "status"]},
            {"table": "order_items", "fields": ["id", "order_id", "menu_item_id", "quantity"]},
            {"table": "payments", "fields": ["id", "order_id", "amount", "status"]}
        ],
        "api_specifications": [
            {"method": "GET", "endpoint": "/api/restaurants", "purpose": "View restaurants"},
            {"method": "GET", "endpoint": "/api/menu/{id}", "purpose": "View a restaurant menu"},
            {"method": "POST", "endpoint": "/api/orders", "purpose": "Place an order"},
            {"method": "GET", "endpoint": "/api/orders/{id}", "purpose": "Track an order"},
            {"method": "POST", "endpoint": "/api/payments", "purpose": "Process a payment"}
        ],
        "architecture": [
            "React provides customer and restaurant interfaces",
            "FastAPI manages menus and orders",
            "PostgreSQL stores restaurant and order data",
            "Payment gateway handles transactions"
        ],
        "development_roadmap": [
            "Phase 1: Design customer and restaurant dashboards",
            "Phase 2: Develop restaurant and menu management",
            "Phase 3: Build cart and order functionality",
            "Phase 4: Integrate payment processing",
            "Phase 5: Test and deploy the application"
        ]
    },

    "library": {
        "project_name": "Library Management System",
        "functional_requirements": [
            "Member registration and login",
            "Book catalogue management",
            "Book search and filtering",
            "Book issue and return management",
            "Book reservation",
            "Due date tracking",
            "Fine calculation records",
            "Admin dashboard"
        ],
        "non_functional_requirements": [
            "Accurate book records",
            "Secure member information",
            "Fast catalogue search",
            "Responsive interface",
            "Reliable database"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API"
        },
        "database_schema": [
            {"table": "members", "fields": ["id", "name", "email"]},
            {"table": "books", "fields": ["id", "title", "author", "isbn", "available_copies"]},
            {"table": "book_issues", "fields": ["id", "member_id", "book_id", "issue_date", "due_date"]},
            {"table": "reservations", "fields": ["id", "member_id", "book_id", "status"]},
            {"table": "fines", "fields": ["id", "member_id", "amount", "status"]}
        ],
        "api_specifications": [
            {"method": "GET", "endpoint": "/api/books", "purpose": "Search books"},
            {"method": "POST", "endpoint": "/api/books", "purpose": "Add a book"},
            {"method": "POST", "endpoint": "/api/issues", "purpose": "Issue a book"},
            {"method": "POST", "endpoint": "/api/returns", "purpose": "Return a book"},
            {"method": "GET", "endpoint": "/api/members/{id}/history", "purpose": "View borrowing history"}
        ],
        "architecture": [
            "React provides member and librarian interfaces",
            "FastAPI handles library operations",
            "PostgreSQL stores books and borrowing records"
        ],
        "development_roadmap": [
            "Phase 1: Design library dashboards",
            "Phase 2: Create member and book management",
            "Phase 3: Implement issue and return workflows",
            "Phase 4: Add reservations and fine records",
            "Phase 5: Test and deploy the system"
        ]
    },

    "social": {
        "project_name": "Social Media Platform",
        "functional_requirements": [
            "User registration and login",
            "User profile management",
            "Create and edit posts",
            "Like and comment on posts",
            "Follow and unfollow users",
            "News feed",
            "Notifications",
            "Post search"
        ],
        "non_functional_requirements": [
            "Secure user authentication",
            "User privacy controls",
            "Responsive interface",
            "Scalable architecture",
            "Reliable content delivery"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API",
            "media_storage": "Cloud File Storage"
        },
        "database_schema": [
            {"table": "users", "fields": ["id", "name", "email", "password"]},
            {"table": "posts", "fields": ["id", "user_id", "content", "created_at"]},
            {"table": "comments", "fields": ["id", "post_id", "user_id", "content"]},
            {"table": "likes", "fields": ["id", "post_id", "user_id"]},
            {"table": "followers", "fields": ["id", "follower_id", "following_id"]},
            {"table": "notifications", "fields": ["id", "user_id", "message", "is_read"]}
        ],
        "api_specifications": [
            {"method": "POST", "endpoint": "/api/register", "purpose": "Register a user"},
            {"method": "POST", "endpoint": "/api/posts", "purpose": "Create a post"},
            {"method": "GET", "endpoint": "/api/feed", "purpose": "View the news feed"},
            {"method": "POST", "endpoint": "/api/likes", "purpose": "Like a post"},
            {"method": "POST", "endpoint": "/api/comments", "purpose": "Comment on a post"},
            {"method": "POST", "endpoint": "/api/follow", "purpose": "Follow a user"}
        ],
        "architecture": [
            "React provides the social media interface",
            "FastAPI manages posts and user interactions",
            "PostgreSQL stores users and social relationships",
            "Cloud storage manages uploaded media"
        ],
        "development_roadmap": [
            "Phase 1: Design user profiles and feed",
            "Phase 2: Implement registration and login",
            "Phase 3: Build posts, likes and comments",
            "Phase 4: Add following and notifications",
            "Phase 5: Test and deploy the platform"
        ]
    }
}


def create_general_blueprint(idea):
    return {
        "project_name": "Custom Software Application",
        "functional_requirements": [
            "User registration and login",
            "User profile management",
            "Core application functionality",
            "Data creation and management",
            "Search and filtering",
            "Dashboard and reports"
        ],
        "non_functional_requirements": [
            "Security and data protection",
            "Responsive user interface",
            "Good application performance",
            "Scalability",
            "Maintainability"
        ],
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Python FastAPI",
            "database": "PostgreSQL",
            "api": "REST API"
        },
        "database_schema": [
            {"table": "users", "fields": ["id", "name", "email", "password"]},
            {"table": "records", "fields": ["id", "user_id", "title", "description", "created_at"]}
        ],
        "api_specifications": [
            {"method": "POST", "endpoint": "/api/register", "purpose": "Register a user"},
            {"method": "POST", "endpoint": "/api/login", "purpose": "Authenticate a user"},
            {"method": "GET", "endpoint": "/api/records", "purpose": "Retrieve application records"},
            {"method": "POST", "endpoint": "/api/records", "purpose": "Create a record"}
        ],
        "architecture": [
            "React handles the user interface",
            "FastAPI handles application logic",
            "PostgreSQL stores application data",
            "REST APIs connect frontend and backend"
        ],
        "development_roadmap": [
            "Phase 1: Gather requirements and design the interface",
            "Phase 2: Develop backend APIs",
            "Phase 3: Create the database",
            "Phase 4: Integrate frontend and backend",
            "Phase 5: Test and deploy the application"
        ]
    }


KEYWORDS = {
    "shopping": {
        "shopping", "ecommerce", "commerce", "cart", "products",
        "orders", "store", "buy", "purchase"
    },
    "learning": {
        "learning", "education", "courses", "students", "lessons",
        "teacher", "teaching", "assessment", "classroom"
    },
    "hospital": {
        "hospital", "patient", "doctor", "medical", "clinic",
        "appointment", "prescription"
    },
    "job": {
        "job", "jobs", "recruitment", "recruiter", "resume",
        "candidate", "vacancy", "career"
    },
    "food": {
        "food", "delivery", "restaurant", "menu", "meal",
        "cooking", "dish"
    },
    "library": {
        "library", "books", "book", "librarian", "borrow",
        "borrowing", "catalogue"
    },
    "social": {
        "social", "media", "posts", "followers", "comments",
        "newsfeed", "community"
    }
}


@app.get("/")
def home():
    return {
        "message": "Welcome to Spec2System AI Backend",
        "status": "Running"
    }


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.post("/api/generate-blueprint")
def generate_blueprint(request: IdeaRequest):
    idea = request.idea.strip()

    if len(idea) < 10:
        raise HTTPException(
            status_code=400,
            detail="Please enter at least 10 characters."
        )

    if len(idea) > 5000:
        raise HTTPException(
            status_code=400,
            detail="Idea must not exceed 5000 characters."
        )

    words = set(
        idea.lower()
        .replace("-", " ")
        .replace("/", " ")
        .split()
    )

    selected_category = "general"

    for category, keywords in KEYWORDS.items():
        if words.intersection(keywords):
            selected_category = category
            break

    if selected_category == "general":
        blueprint = create_general_blueprint(idea)
    else:
        blueprint = PROJECT_TEMPLATES[selected_category].copy()

    blueprint["original_idea"] = idea
    blueprint["generation_type"] = "Rule-based prototype"
    blueprint["detected_category"] = selected_category
    blueprint["ai_generated"] = False

    return blueprint
