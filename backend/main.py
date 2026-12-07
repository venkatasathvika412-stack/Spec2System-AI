
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import re

app = FastAPI(
    title="Spec2System AI",
    description="Universal Software Blueprint Generator",
    version="2.1.0"
)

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


class BlueprintRequest(BaseModel):
    idea: str = Field(min_length=10, max_length=5000)


STOP_WORDS = {
    "the", "and", "for", "with", "that", "this", "from",
    "into", "their", "they", "them", "which", "where",
    "when", "what", "how", "who", "will", "would",
    "should", "could", "can", "may", "might", "must",
    "have", "has", "had", "are", "was", "were", "been",
    "being", "using", "used", "use", "build", "create",
    "develop", "design", "make", "want", "need", "application",
    "system", "software", "platform", "project", "app",
    "user", "users", "based", "also", "provide", "provides",
    "allow", "allows", "enable", "enables", "include",
    "includes", "such", "like", "through", "its", "our",
    "your", "all", "any", "each", "more", "about",
    "manage", "management"
}


def clean_name(word):
    word = re.sub(r"[^a-zA-Z0-9]", "", word)
    return word[:1].upper() + word[1:].lower() if word else ""


def extract_concepts(idea):
    words = re.findall(r"\b[a-zA-Z][a-zA-Z0-9-]{2,}\b", idea.lower())
    concepts = []

    for word in words:
        if word not in STOP_WORDS and word not in concepts:
            concepts.append(word)

    return concepts[:12]


def extract_actions(idea):
    patterns = {
        "register": ["register", "registration", "sign up"],
        "login": ["login", "log in", "sign in", "authenticate"],
        "search": ["search", "find", "filter"],
        "create": ["create", "add", "submit", "upload"],
        "manage": ["manage", "update", "edit", "maintain"],
        "track": ["track", "monitor", "follow"],
        "analyze": ["analyze", "analyse", "calculate", "predict"],
        "notify": ["notify", "notification", "alert", "remind"],
        "report": ["report", "dashboard", "analytics"],
        "payment": ["payment", "pay", "billing", "transaction"],
        "approve": ["approve", "verify", "validate"],
        "recommend": ["recommend", "suggest", "personalize"],
        "communicate": ["message", "chat", "communicate", "contact"],
        "book": ["book", "booking", "schedule", "reserve"],
        "delete": ["delete", "remove", "cancel"],
        "generate": ["generate", "produce", "export"]
    }

    text = idea.lower()
    found = []

    for action, keywords in patterns.items():
        if any(keyword in text for keyword in keywords):
            found.append(action)

    return found or ["create", "manage", "search", "track"]


def make_project_name(idea):
    words = re.findall(r"\b[a-zA-Z0-9]+\b", idea)

    ignored = {
        "develop", "create", "build", "design", "make",
        "an", "a", "the", "for", "with", "using"
    }

    useful = [
        word.capitalize()
        for word in words
        if word.lower() not in ignored
    ]

    return " ".join(useful[:5]) or "Custom Software Project"


def generate_functional_requirements(concepts, actions):
    requirements = [
        "The system shall provide an interface appropriate for its intended users.",
        "The system shall allow authorized users to access relevant application features.",
        "The system shall store and retrieve application information.",
        "The system shall validate user input before processing.",
        "The system shall display clear success and error messages."
    ]

    action_requirements = {
        "register": "The system shall support user registration and account creation.",
        "login": "The system shall provide user authentication and login.",
        "search": "The system shall provide search and filtering capabilities.",
        "create": "The system shall allow users to create and submit relevant records.",
        "manage": "The system shall support viewing, editing and managing records.",
        "track": "The system shall provide tracking and status monitoring.",
        "analyze": "The system shall analyze available information and present useful results.",
        "notify": "The system shall generate relevant notifications and alerts.",
        "report": "The system shall provide dashboards and reports.",
        "payment": "The system shall support payment and transaction management.",
        "approve": "The system shall support verification and approval workflows.",
        "recommend": "The system shall provide relevant recommendations.",
        "communicate": "The system shall support communication between relevant users.",
        "book": "The system shall support booking and scheduling.",
        "delete": "The system shall allow authorized removal or cancellation of records.",
        "generate": "The system shall generate and export requested information."
    }

    for action in actions:
        if action in action_requirements:
            requirements.append(action_requirements[action])

    if concepts:
        requirements.append(
            "The system shall provide features related to: "
            + ", ".join(concepts[:8]) + "."
        )

    return list(dict.fromkeys(requirements))


def generate_non_functional_requirements():
    return [
        {"category": "Security", "requirement": "Protect application data and prevent unauthorized access."},
        {"category": "Performance", "requirement": "Process requests efficiently and provide timely responses."},
        {"category": "Scalability", "requirement": "Support increasing users and data volumes."},
        {"category": "Reliability", "requirement": "Handle errors gracefully and maintain data consistency."},
        {"category": "Usability", "requirement": "Provide a simple, accessible and responsive interface."},
        {"category": "Maintainability", "requirement": "Use modular components and organized code."},
        {"category": "Compatibility", "requirement": "Support commonly used modern browsers and devices."}
    ]


def generate_database_schema(concepts):
    tables = [
        {
            "name": "Users",
            "description": "Stores application user accounts.",
            "fields": [
                {"name": "user_id", "type": "INTEGER", "key": "PRIMARY KEY"},
                {"name": "name", "type": "VARCHAR(100)", "key": ""},
                {"name": "email", "type": "VARCHAR(150)", "key": "UNIQUE"},
                {"name": "password_hash", "type": "VARCHAR(255)", "key": ""},
                {"name": "created_at", "type": "DATETIME", "key": ""}
            ]
        },
        {
            "name": "Projects",
            "description": "Stores main application records.",
            "fields": [
                {"name": "project_id", "type": "INTEGER", "key": "PRIMARY KEY"},
                {"name": "title", "type": "VARCHAR(200)", "key": ""},
                {"name": "description", "type": "TEXT", "key": ""},
                {"name": "status", "type": "VARCHAR(50)", "key": ""},
                {"name": "created_by", "type": "INTEGER", "key": "FOREIGN KEY"},
                {"name": "created_at", "type": "DATETIME", "key": ""}
            ]
        },
        {
            "name": "ActivityLogs",
            "description": "Stores important application activities.",
            "fields": [
                {"name": "log_id", "type": "INTEGER", "key": "PRIMARY KEY"},
                {"name": "user_id", "type": "INTEGER", "key": "FOREIGN KEY"},
                {"name": "activity", "type": "TEXT", "key": ""},
                {"name": "created_at", "type": "DATETIME", "key": ""}
            ]
        }
    ]

    for concept in concepts[:4]:
        table_name = clean_name(concept)

        if table_name.lower() in ["users", "projects", "activitylogs"]:
            continue

        tables.append({
            "name": table_name,
            "description": "Stores information related to " + concept + ".",
            "fields": [
                {"name": "id", "type": "INTEGER", "key": "PRIMARY KEY"},
                {"name": "name", "type": "VARCHAR(150)", "key": ""},
                {"name": "description", "type": "TEXT", "key": ""},
                {"name": "status", "type": "VARCHAR(50)", "key": ""},
                {"name": "created_at", "type": "DATETIME", "key": ""}
            ]
        })

    return tables


def generate_api_specifications(actions):
    endpoints = [
        {"method": "GET", "endpoint": "/api/health", "purpose": "Check application availability."},
        {"method": "GET", "endpoint": "/api/users", "purpose": "Retrieve authorized user information."},
        {"method": "POST", "endpoint": "/api/users", "purpose": "Create a user account."}
    ]

    action_endpoints = {
        "register": ("POST", "/api/register", "Register a new user."),
        "login": ("POST", "/api/login", "Authenticate a user."),
        "search": ("GET", "/api/search", "Search application records."),
        "create": ("POST", "/api/records", "Create a new application record."),
        "manage": ("PUT", "/api/records/{id}", "Update an existing record."),
        "track": ("GET", "/api/tracking/{id}", "Retrieve tracking information."),
        "analyze": ("POST", "/api/analyze", "Analyze available information."),
        "notify": ("GET", "/api/notifications", "Retrieve notifications."),
        "report": ("GET", "/api/reports", "Generate application reports."),
        "payment": ("POST", "/api/payments", "Process a payment request."),
        "approve": ("PUT", "/api/approvals/{id}", "Update approval status."),
        "recommend": ("GET", "/api/recommendations", "Retrieve recommendations."),
        "communicate": ("POST", "/api/messages", "Send a communication message."),
        "book": ("POST", "/api/bookings", "Create a booking."),
        "delete": ("DELETE", "/api/records/{id}", "Delete or cancel a record."),
        "generate": ("POST", "/api/generate", "Generate requested information.")
    }

    for action in actions:
        if action in action_endpoints:
            method, endpoint, purpose = action_endpoints[action]
            endpoints.append({
                "method": method,
                "endpoint": endpoint,
                "purpose": purpose
            })

    return endpoints


def generate_architecture():
    return [
        {
            "layer": "Presentation Layer",
            "description": "Provides the user interface and accepts user input."
        },
        {
            "layer": "Application Layer",
            "description": "Processes requests and implements application operations."
        },
        {
            "layer": "Data Layer",
            "description": "Stores and retrieves application information."
        },
        {
            "layer": "Integration Layer",
            "description": "Connects external services and APIs when required."
        }
    ]


def generate_roadmap():
    return [
        {
            "phase": "Phase 1: Requirement Analysis",
            "tasks": [
                "Understand the project objective and scope.",
                "Identify intended users and their needs.",
                "Finalize functional and non-functional requirements."
            ]
        },
        {
            "phase": "Phase 2: System Design",
            "tasks": [
                "Design the database and relationships.",
                "Define API endpoints and data structures.",
                "Prepare the system architecture and UI design."
            ]
        },
        {
            "phase": "Phase 3: Frontend Development",
            "tasks": [
                "Create application pages and reusable components.",
                "Implement user interactions and form validation.",
                "Connect the frontend to backend APIs."
            ]
        },
        {
            "phase": "Phase 4: Backend Development",
            "tasks": [
                "Implement project-specific application logic.",
                "Develop and test API endpoints.",
                "Connect the database and implement access controls."
            ]
        },
        {
            "phase": "Phase 5: Testing",
            "tasks": [
                "Perform functional and integration testing.",
                "Validate API responses and database operations.",
                "Check security, performance and error handling."
            ]
        },
        {
            "phase": "Phase 6: Deployment and Maintenance",
            "tasks": [
                "Prepare the production environment.",
                "Deploy the frontend and backend.",
                "Monitor performance, fix issues and maintain the application."
            ]
        }
    ]


def generate_completeness(blueprint):
    sections = [
        ("Project Overview", bool(blueprint["project_name"] and blueprint["original_idea"])),
        ("Functional Requirements", bool(blueprint["functional_requirements"])),
        ("Non-Functional Requirements", bool(blueprint["non_functional_requirements"])),
        ("Technology Stack", bool(blueprint["technology_stack"])),
        ("Database Schema", bool(blueprint["database_schema"])),
        ("API Specifications", bool(blueprint["api_specifications"])),
        ("System Architecture", bool(blueprint["architecture"])),
        ("Development Roadmap", bool(blueprint["roadmap"]))
    ]

    completed = sum(1 for _, present in sections if present)

    return {
        "completed_sections": completed,
        "total_sections": len(sections),
        "percentage": round(completed / len(sections) * 100),
        "status": "All required sections are populated." if completed == len(sections)
                  else "Some sections need additional information.",
        "sections": [
            {"name": name, "status": "Complete" if present else "Missing"}
            for name, present in sections
        ],
        "note": "This is a basic presence check, not a validation of technical correctness."
    }


def generate_blueprint(idea):
    concepts = extract_concepts(idea)
    actions = extract_actions(idea)

    roadmap = generate_roadmap()
    architecture = generate_architecture()

    blueprint = {
        "project_name": make_project_name(idea),
        "original_idea": idea,

        "functional_requirements": generate_functional_requirements(
            concepts, actions
        ),

        "non_functional_requirements": generate_non_functional_requirements(),

        "technology_stack": {
            "frontend": "React.js, HTML, CSS and JavaScript",
            "backend": "Python with FastAPI",
            "database": "PostgreSQL or SQLite depending on project scale",
            "api": "REST API",
            "tools": "Visual Studio Code and Git"
        },

        "database_schema": generate_database_schema(concepts),

        "api_specifications": generate_api_specifications(actions),

        "architecture": architecture,

        # Both names are returned for frontend compatibility.
        "roadmap": roadmap,
        "development_roadmap": roadmap,

        "detected_category": "Universal software project",
        "generation_type": "Universal rule-based generation",
        "ai_generated": False,
        "extracted_concepts": concepts,
        "detected_actions": actions
    }

    blueprint["blueprint_completeness"] = generate_completeness(blueprint)

    return blueprint


@app.get("/")
def home():
    return {
        "message": "Spec2System AI Universal Blueprint API is running",
        "version": "2.1.0"
    }


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.post("/api/generate-blueprint")
def create_blueprint(request: BlueprintRequest):
    idea = request.idea.strip()

    if len(idea) < 10:
        raise HTTPException(
            status_code=400,
            detail="Please enter a more detailed software idea."
        )

    try:
        return generate_blueprint(idea)
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Blueprint generation failed: " + str(error)
        )
