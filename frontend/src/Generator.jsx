
import { useState } from "react";
import "./Generator.css";

const API_URL = "https://spec2system-ai.onrender.com/api/generate-blueprint";

function Generator() {
  const [idea, setIdea] = useState("");
  const [blueprint, setBlueprint] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [activePage, setActivePage] = useState("overview");
  const [testResults, setTestResults] = useState(null);
  const [testing, setTesting] = useState(false);

  const [history, setHistory] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("spec2system_history") || "[]");
    } catch {
      return [];
    }
  });

  const saveHistory = (projects) => {
    setHistory(projects);
    localStorage.setItem("spec2system_history", JSON.stringify(projects));
  };

  const handleGenerate = async () => {
    if (idea.trim().length < 10) {
      setError("Please enter at least 10 characters.");
      return;
    }

    setLoading(true);
    setError("");
    setBlueprint(null);
    setTestResults(null);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ idea: idea.trim() })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Blueprint generation failed.");
      }

      setBlueprint(data);

      const project = {
        id: Date.now(),
        name: data.project_name || "Untitled Project",
        category: data.detected_category || "General",
        idea: idea.trim(),
        date: new Date().toLocaleString(),
        blueprint: data
      };

      saveHistory([project, ...history]);
    } catch (err) {
      setError(
        err.message.includes("Failed to fetch")
          ? "Could not connect to the deployed backend. Please check the backend service and try again."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  };

  const openProject = (project) => {
    setIdea(project.idea);
    setBlueprint(project.blueprint);
    setTestResults(null);
    setError("");
    setActivePage("generate");
  };

  const deleteProject = (id) => {
    saveHistory(history.filter((project) => project.id !== id));
  };

  const isFilled = (value) => {
    if (Array.isArray(value)) return value.length > 0;
    if (value && typeof value === "object") {
      return Object.keys(value).length > 0;
    }
    return Boolean(value);
  };

  const renderValue = (value) => {
    if (value === null || value === undefined) return "Not specified";

    if (Array.isArray(value)) {
      return value.map((item, index) => (
        <div key={index} className="nested-value">
          {renderValue(item)}
        </div>
      ));
    }

    if (typeof value === "object") {
      return (
        <div className="nested-object">
          {Object.entries(value).map(([key, item]) => (
            <div className="nested-detail" key={key}>
              <strong>{key.replaceAll("_", " ")}:</strong>
              <span>{renderValue(item)}</span>
            </div>
          ))}
        </div>
      );
    }

    return String(value);
  };

  const renderList = (items) => {
    if (!Array.isArray(items) || items.length === 0) {
      return <p>No information available.</p>;
    }

    return (
      <ul className="blueprint-list">
        {items.map((item, index) => (
          <li key={index}>{renderValue(item)}</li>
        ))}
      </ul>
    );
  };

  const renderDatabase = (schema) => {
    if (!isFilled(schema)) {
      return <p>No database schema available.</p>;
    }

    const tables = Array.isArray(schema)
      ? schema
      : Object.entries(schema).map(([name, value]) => ({
          name,
          fields: value
        }));

    return (
      <div className="schema-grid">
        {tables.map((table, index) => {
          const name =
            table.table ||
            table.table_name ||
            table.name ||
            `Table ${index + 1}`;

          const fields = table.fields || table.columns || [];

          return (
            <div className="schema-table" key={index}>
              <div className="schema-table-heading">
                <span className="schema-table-icon">▦</span>
                <h3>{name}</h3>
              </div>

              {table.description && <p>{table.description}</p>}

              {Array.isArray(fields) ? (
                <div className="schema-fields">
                  {fields.map((field, fieldIndex) => {
                    const fieldName =
                      typeof field === "object" && field !== null
                        ? field.name || field.field || field.column || "Field"
                        : field;

                    const fieldType =
                      typeof field === "object" && field !== null
                        ? field.type || field.data_type || "Field"
                        : "Field";

                    const keyType =
                      typeof field === "object" && field !== null
                        ? field.key
                        : "";

                    return (
                      <div className="schema-field" key={fieldIndex}>
                        <span>{fieldName}</span>
                        <small>
                          {fieldType} {keyType ? `• ${keyType}` : ""}
                        </small>
                      </div>
                    );
                  })}
                </div>
              ) : (
                <p>{renderValue(fields)}</p>
              )}
            </div>
          );
        })}
      </div>
    );
  };

  const renderAPIs = (apis) => {
    if (!Array.isArray(apis) || apis.length === 0) {
      return <p>No API specifications available.</p>;
    }

    return (
      <div className="api-list">
        {apis.map((api, index) => {
          if (typeof api === "string") {
            return (
              <div className="api-item" key={index}>
                <span className="api-method">API</span>
                <p>{api}</p>
              </div>
            );
          }

          const method = api.method || api.http_method || "API";
          const endpoint =
            api.endpoint ||
            api.path ||
            api.url ||
            api.route ||
            `Endpoint ${index + 1}`;

          return (
            <div className="api-item" key={index}>
              <div className="api-heading">
                <span className={`api-method method-${String(method).toLowerCase()}`}>
                  {method}
                </span>
                <strong>{endpoint}</strong>
              </div>

              {(api.description || api.purpose) && (
                <p>{api.description || api.purpose}</p>
              )}

              {Object.entries(api)
                .filter(([key]) =>
                  ![
                    "method",
                    "http_method",
                    "endpoint",
                    "path",
                    "url",
                    "route",
                    "description",
                    "purpose"
                  ].includes(key)
                )
                .map(([key, value]) => (
                  <div className="api-detail" key={key}>
                    <strong>{key.replaceAll("_", " ")}</strong>
                    <span>{renderValue(value)}</span>
                  </div>
                ))}
            </div>
          );
        })}
      </div>
    );
  };

  const renderTechnology = (stack) => {
    if (!isFilled(stack)) {
      return <p>No technology stack available.</p>;
    }

    return (
      <div className="technology-grid">
        {Object.entries(stack).map(([key, value]) => (
          <div className="technology-item" key={key}>
            <span>{key.replaceAll("_", " ")}</span>
            <strong>{renderValue(value)}</strong>
          </div>
        ))}
      </div>
    );
  };

  const renderArchitecture = (architecture) => {
    if (!isFilled(architecture)) {
      return <p>No system architecture available.</p>;
    }

    if (Array.isArray(architecture)) {
      return (
        <div className="architecture-grid">
          {architecture.map((layer, index) => (
            <div className="result-card" key={index}>
              <h3>{layer.layer || `Layer ${index + 1}`}</h3>
              <p>{layer.description || renderValue(layer)}</p>
            </div>
          ))}
        </div>
      );
    }

    return renderValue(architecture);
  };

  const renderRoadmap = () => {
    const roadmap =
      blueprint.roadmap || blueprint.development_roadmap;

    if (!Array.isArray(roadmap) || roadmap.length === 0) {
      return <p>No development roadmap available.</p>;
    }

    return (
      <div className="roadmap-list">
        {roadmap.map((phase, index) => {
          const tasks = phase.tasks || phase.activities || [];

          return (
            <div className="roadmap-phase" key={index}>
              <div className="roadmap-phase-number">{index + 1}</div>

              <div className="roadmap-phase-content">
                <h3>
                  {phase.phase || phase.title || `Phase ${index + 1}`}
                </h3>

                {phase.description && <p>{phase.description}</p>}

                {Array.isArray(tasks) && tasks.length > 0 ? (
                  <ul>
                    {tasks.map((task, taskIndex) => (
                      <li key={taskIndex}>{renderValue(task)}</li>
                    ))}
                  </ul>
                ) : (
                  <p>No tasks specified for this phase.</p>
                )}
              </div>
            </div>
          );
        })}
      </div>
    );
  };

  const getCompleteness = (data = blueprint) => {
    if (!data) return { sections: [], completed: 0, total: 8, percentage: 0 };

    const sections = [
      {
        name: "Project Overview",
        present: isFilled(data.project_name) &&
          isFilled(data.original_idea)
      },
      {
        name: "Functional Requirements",
        present: isFilled(data.functional_requirements)
      },
      {
        name: "Non-Functional Requirements",
        present: isFilled(data.non_functional_requirements)
      },
      {
        name: "Technology Stack",
        present: isFilled(data.technology_stack)
      },
      {
        name: "Database Schema",
        present: isFilled(data.database_schema)
      },
      {
        name: "API Specifications",
        present: isFilled(data.api_specifications)
      },
      {
        name: "System Architecture",
        present: isFilled(data.architecture)
      },
      {
        name: "Development Roadmap",
        present: isFilled(data.roadmap || data.development_roadmap)
      }
    ];

    const completed = sections.filter((section) => section.present).length;

    return {
      sections,
      completed,
      total: sections.length,
      percentage: Math.round((completed / sections.length) * 100)
    };
  };

  const renderCompleteness = () => {
    const result = getCompleteness();

    return (
      <div className="completeness-container">
        <div className="completeness-summary">
          <div>
            <h3>Blueprint Completion</h3>
            <p>
              {result.completed} out of {result.total} required sections populated
            </p>
          </div>

          <div className="completeness-percentage">
            {result.percentage}%
          </div>
        </div>

        <div className="completeness-progress">
          <div
            className="completeness-progress-fill"
            style={{ width: `${result.percentage}%` }}
          />
        </div>

        <div className="completeness-grid">
          {result.sections.map((section, index) => (
            <div className="completeness-item" key={index}>
              <span className={section.present ? "complete-icon" : "missing-icon"}>
                {section.present ? "✓" : "!"}
              </span>

              <span>{section.name}</span>

              <strong className={section.present ? "complete-text" : "missing-text"}>
                {section.present ? "Complete" : "Missing"}
              </strong>
            </div>
          ))}
        </div>

        <p className="completeness-note">
          This score checks whether required sections contain information.
          It does not guarantee technical accuracy or implementation readiness.
        </p>
      </div>
    );
  };

  // TESTING CENTER
  const runBlueprintTests = () => {
    const data = blueprint || history[0]?.blueprint;

    if (!data) {
      setTestResults([]);
      return;
    }

    setTesting(true);

    const roadmap = data.roadmap || data.development_roadmap;
    const database = data.database_schema;
    const apis = data.api_specifications;
    const architecture = data.architecture;

    const databaseTables = Array.isArray(database)
      ? database
      : database && typeof database === "object"
        ? Object.values(database)
        : [];

    const hasDatabaseFields = databaseTables.some((table) => {
      const fields = table?.fields || table?.columns;
      return Array.isArray(fields) ? fields.length > 0 : isFilled(fields);
    });

    const hasApiDetails = Array.isArray(apis) && apis.some((api) => {
      if (typeof api === "string") return api.trim().length > 0;
      return Boolean(
        api &&
        (api.endpoint || api.path || api.url || api.route) &&
        (api.method || api.http_method)
      );
    });

    const hasRoadmapTasks = Array.isArray(roadmap) && roadmap.some((phase) => {
      const tasks = phase?.tasks || phase?.activities;
      return Array.isArray(tasks) && tasks.length > 0;
    });

    const checks = [
      {
        name: "Project Overview",
        description: "Checks project name and original idea.",
        passed: isFilled(data.project_name) && isFilled(data.original_idea)
      },
      {
        name: "Functional Requirements",
        description: "Checks whether functional requirements are provided.",
        passed: Array.isArray(data.functional_requirements)
          ? data.functional_requirements.length > 0
          : isFilled(data.functional_requirements)
      },
      {
        name: "Non-Functional Requirements",
        description: "Checks whether non-functional requirements are provided.",
        passed: Array.isArray(data.non_functional_requirements)
          ? data.non_functional_requirements.length > 0
          : isFilled(data.non_functional_requirements)
      },
      {
        name: "Technology Stack",
        description: "Checks whether technology choices are specified.",
        passed: isFilled(data.technology_stack)
      },
      {
        name: "Database Schema",
        description: "Checks database tables and their fields.",
        passed: databaseTables.length > 0 && hasDatabaseFields
      },
      {
        name: "API Specifications",
        description: "Checks API endpoints and method details.",
        passed: hasApiDetails
      },
      {
        name: "System Architecture",
        description: "Checks whether architecture information is provided.",
        passed: isFilled(architecture)
      },
      {
        name: "Development Roadmap",
        description: "Checks roadmap phases and development tasks.",
        passed: Array.isArray(roadmap) &&
          roadmap.length > 0 &&
          hasRoadmapTasks
      }
    ];

    setTestResults(checks);
    setTesting(false);
  };

  const renderTesting = () => {
    const selectedBlueprint = blueprint || history[0]?.blueprint;

    const passed = testResults
      ? testResults.filter((test) => test.passed).length
      : 0;

    const total = testResults?.length || 8;
    const percentage = testResults
      ? Math.round((passed / total) * 100)
      : 0;

    return (
      <div>
        <div className="dashboard-welcome">
          <p className="generator-tag">QUALITY ASSURANCE</p>
          <h1>Blueprint Testing Center</h1>
          <p>Validate the structure and completeness of your generated software blueprint.</p>
        </div>

        <div className="result-card" style={{ marginBottom: 22 }}>
          <h2>Test Your Blueprint</h2>

          {selectedBlueprint ? (
            <>
              <p>
                Selected project: <strong>{selectedBlueprint.project_name || "Untitled Project"}</strong>
              </p>
              <p>
                Run automated structural checks on your latest generated blueprint.
              </p>
              <button
                onClick={runBlueprintTests}
                disabled={testing}
                style={{
                  padding: "13px 25px",
                  border: "none",
                  borderRadius: 8,
                  background: "#6655df",
                  color: "#fff",
                  fontWeight: 600,
                  cursor: testing ? "wait" : "pointer",
                  marginTop: 12
                }}
              >
                {testing ? "Running Tests..." : "▶ Run Blueprint Tests"}
              </button>
            </>
          ) : (
            <>
              <p>You haven't generated a blueprint yet.</p>
              <button onClick={() => setActivePage("generate")}>
                Generate a Blueprint
              </button>
            </>
          )}
        </div>

        {testResults && (
          <>
            <div className="dashboard-stats">
              <div className="stat-card">
                <span className="stat-icon">🧪</span>
                <div><h2>{total}</h2><p>Total Tests</p></div>
              </div>

              <div className="stat-card">
                <span className="stat-icon">✅</span>
                <div><h2>{passed}</h2><p>Tests Passed</p></div>
              </div>

              <div className="stat-card">
                <span className="stat-icon">❌</span>
                <div><h2>{total - passed}</h2><p>Tests Failed</p></div>
              </div>
            </div>

            <div className="result-card">
              <h2>Testing Summary</h2>

              <div style={{
                fontSize: 38,
                fontWeight: 800,
                color: percentage === 100 ? "#16a36a" : "#6655df",
                margin: "15px 0"
              }}>
                {percentage}%
              </div>

              <div style={{
                height: 12,
                background: "#e9eaf0",
                borderRadius: 20,
                overflow: "hidden"
              }}>
                <div style={{
                  width: `${percentage}%`,
                  height: "100%",
                  background: percentage === 100 ? "#16a36a" : "#6655df",
                  transition: "width 0.3s"
                }} />
              </div>

              <p style={{ marginTop: 14 }}>
                {passed === total
                  ? "All structural validation checks passed!"
                  : "Some checks failed. Review the results below and improve the blueprint."}
              </p>
            </div>

            <div className="result-card">
              <h2>Individual Test Results</h2>

              {testResults.map((test, index) => (
                <div
                  key={index}
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    gap: 15,
                    padding: "16px 10px",
                    borderBottom: "1px solid #e9eaf0",
                    flexWrap: "wrap"
                  }}
                >
                  <div>
                    <strong>{index + 1}. {test.name}</strong>
                    <p style={{ margin: "5px 0 0", color: "#777", fontSize: 13 }}>
                      {test.description}
                    </p>
                  </div>

                  <span style={{
                    color: test.passed ? "#138a59" : "#d64a4a",
                    fontWeight: 700
                  }}>
                    {test.passed ? "✓ PASSED" : "✕ FAILED"}
                  </span>
                </div>
              ))}
            </div>
          </>
        )}

        <div className="result-card">
          <h2>About These Tests</h2>
          <p>
            These checks validate the presence and basic structure of blueprint
            sections. They do not execute application code, connect to a generated
            database, test live API endpoints, or prove that the proposed design
            is technically correct.
          </p>
        </div>
      </div>
    );
  };

  const renderBlueprint = () => {
    if (!blueprint) return null;

    return (
      <section className="blueprint-results">
        <div className="blueprint-heading">
          <p className="generator-tag">GENERATED DEVELOPMENT PLAN</p>
          <h1>{blueprint.project_name}</h1>
          <h2>{blueprint.detected_category} Application</h2>
          <p>{blueprint.original_idea}</p>

          <button
            className="download-pdf-button no-print"
            onClick={() => window.print()}
          >
            Download Blueprint as PDF
          </button>
        </div>

        <div className="result-card">
          <h2>01. Functional Requirements</h2>
          {renderList(blueprint.functional_requirements)}
        </div>

        <div className="result-card">
          <h2>02. Non-Functional Requirements</h2>
          {renderList(blueprint.non_functional_requirements)}
        </div>

        <div className="result-card">
          <h2>03. Technology Stack</h2>
          {renderTechnology(blueprint.technology_stack)}
        </div>

        <div className="result-card">
          <h2>04. Database Schema</h2>
          {renderDatabase(blueprint.database_schema)}
        </div>

        <div className="result-card">
          <h2>05. API Specifications</h2>
          {renderAPIs(blueprint.api_specifications)}
        </div>

        <div className="result-card">
          <h2>06. System Architecture</h2>
          {renderArchitecture(blueprint.architecture)}
        </div>

        <div className="result-card">
          <h2>07. Development Roadmap</h2>
          {renderRoadmap()}
        </div>

        <div className="result-card validation-card">
          <h2>08. Blueprint Completeness</h2>
          {renderCompleteness()}
        </div>
      </section>
    );
  };

  const renderOverview = () => (
    <>
      <div className="dashboard-welcome">
        <p className="generator-tag">WORKSPACE OVERVIEW</p>
        <h1>Welcome to your Dashboard</h1>
        <p>Turn your software ideas into structured development blueprints.</p>
      </div>

      <div className="dashboard-stats">
        <div className="stat-card">
          <span className="stat-icon">📁</span>
          <div>
            <h2>{history.length}</h2>
            <p>Total Projects</p>
          </div>
        </div>

        <div className="stat-card">
          <span className="stat-icon">📋</span>
          <div>
            <h2>{history.length}</h2>
            <p>Blueprints Created</p>
          </div>
        </div>

        <button
          type="button"
          className="stat-card"
          onClick={() => {
            if (history.length > 0) {
              openProject(history[0]);
            } else {
              setActivePage("generate");
            }
          }}
          style={{
            cursor: "pointer",
            textAlign: "left",
            font: "inherit",
            border: "none",
            width: "100%"
          }}
          title="Open your latest blueprint"
        >
          <span className="stat-icon">⚙️</span>
          <div>
            <h2>8</h2>
            <p>Blueprint Sections</p>
          </div>
        </button>
      </div>

      <div className="dashboard-create-card">
        <div>
          <p className="generator-tag">START A NEW PROJECT</p>
          <h2>What do you want to build?</h2>
          <p>Generate requirements, database design, APIs, architecture and a roadmap.</p>
        </div>

        <button onClick={() => setActivePage("generate")}>
          + Create Blueprint
        </button>
      </div>

      <div className="dashboard-recent">
        <div className="section-heading">
          <div>
            <h2>Recent Projects</h2>
            <p>Your recently generated blueprints.</p>
          </div>

          <button onClick={() => setActivePage("projects")}>View All</button>
        </div>

        {history.length === 0 ? (
          <div className="empty-history">
            <h3>No projects created yet</h3>
            <p>Your generated projects will appear here.</p>
          </div>
        ) : history.slice(0, 4).map((project) => (
          <div className="history-item" key={project.id}>
            <div className="history-info">
              <h3>{project.name}</h3>
              <p>{project.category}</p>
              <span>{project.date}</span>
            </div>

            <button
              className="history-open"
              onClick={() => openProject(project)}
            >
              Open
            </button>
          </div>
        ))}
      </div>
    </>
  );

  const renderGenerator = () => (
    <>
      <div className="dashboard-welcome">
        <p className="generator-tag">BLUEPRINT GENERATOR</p>
        <h1>Create Your Blueprint</h1>
        <p>Describe your software idea and generate an organized development plan.</p>
      </div>

      <div className="idea-card">
        <label htmlFor="software-idea">Describe Your Software Idea</label>

        <textarea
          id="software-idea"
          value={idea}
          onChange={(event) => setIdea(event.target.value)}
          placeholder="Describe the application you want to build..."
          rows={7}
        />

        <div className="idea-footer">
          <span>{idea.length} characters</span>

          <button onClick={handleGenerate} disabled={loading}>
            {loading ? "Generating..." : "Generate Blueprint →"}
          </button>
        </div>

        {error && <p className="generator-error">{error}</p>}
      </div>

      {renderBlueprint()}
    </>
  );

  const renderProjects = () => (
    <>
      <div className="dashboard-welcome">
        <p className="generator-tag">YOUR WORKSPACE</p>
        <h1>My Projects</h1>
        <p>View and manage your generated blueprints.</p>
      </div>

      {history.length === 0 ? (
        <div className="empty-history">
          <h3>No projects available</h3>
          <button onClick={() => setActivePage("generate")}>Create Project</button>
        </div>
      ) : (
        <div className="projects-grid">
          {history.map((project) => (
            <div className="project-card" key={project.id}>
              <span className="project-category">{project.category}</span>
              <h3>{project.name}</h3>
              <p>{project.idea}</p>
              <span className="project-date">{project.date}</span>

              <div className="project-actions">
                <button
                  className="history-open"
                  onClick={() => openProject(project)}
                >
                  Open Blueprint
                </button>

                <button
                  className="history-delete"
                  onClick={() => deleteProject(project.id)}
                >
                  Delete
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </>
  );

  return (
    <div className="app-dashboard">
      <aside className="dashboard-sidebar no-print">
        <div className="sidebar-brand">
          <div className="brand-symbol">S</div>
          <div>
            <h2>Spec2System</h2>
            <span>AI WORKSPACE</span>
          </div>
        </div>

        <p className="sidebar-label">MENU</p>

        <button
          className={activePage === "overview" ? "active" : ""}
          onClick={() => setActivePage("overview")}
        >
          ▦ Overview
        </button>

        <button
          className={activePage === "generate" ? "active" : ""}
          onClick={() => setActivePage("generate")}
        >
          ✦ Generate Blueprint
        </button>

        <button
          className={activePage === "projects" ? "active" : ""}
          onClick={() => setActivePage("projects")}
        >
          ▤ My Projects
        </button>

        <button
          className={activePage === "testing" ? "active" : ""}
          onClick={() => {
            setTestResults(null);
            setActivePage("testing");
          }}
        >
          🧪 Testing Center
        </button>

        <div className="sidebar-bottom">
          <p className="sidebar-label">WORKSPACE</p>
          <div className="sidebar-note">
            <span>✦</span>
            <p>Plan smarter. Build better.</p>
          </div>
        </div>
      </aside>

      <div className="dashboard-main">
        <header className="dashboard-topbar no-print">
          <div>
            Workspace <strong>/ {
              activePage === "overview"
                ? "Overview"
                : activePage === "generate"
                  ? "Generate Blueprint"
                  : activePage === "projects"
                    ? "My Projects"
                    : "Testing Center"
            }</strong>
          </div>

          <div className="topbar-status">
            <span className="status-dot"></span>
            Prototype Workspace
          </div>
        </header>

        <main className="dashboard-content">
          {activePage === "overview" && renderOverview()}
          {activePage === "generate" && renderGenerator()}
          {activePage === "projects" && renderProjects()}
          {activePage === "testing" && renderTesting()}
        </main>
      </div>
    </div>
  );
}

export default Generator;
