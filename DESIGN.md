

\# System Design — Embeddable Widget \& Lead-Capture Platform



\## 1. Project Overview



This platform allows a business owner to create an embeddable form widget and collect visitor submissions from an external website.



The platform validates submissions, protects against spam, enriches visitor information using IP geolocation, stores leads, and provides dashboard analytics.



\## 2. Main Actors



1\. Widget Owner — creates and manages widgets.

2\. Customer Website — displays the embedded widget.

3\. Website Visitor — fills and submits the form.

4\. Platform Backend — validates, processes and stores submissions.



\## 3. Architecture



Widget Owner

&#x20;   |

&#x20;   v

FastAPI Widget Management API

&#x20;   |

&#x20;   v

Database (Widgets and Submissions)



Customer Website

&#x20;   |

&#x20;   v

Embeddable JavaScript Widget

&#x20;   |

&#x20;   v

Public Widget Config API

&#x20;   |

&#x20;   v

Visitor Form



Visitor

&#x20;   |

&#x20;   v

Public Submission API

&#x20;   |

&#x20;   v

Validation and CORS

&#x20;   |

&#x20;   v

Rate Limiting and Spam Protection

&#x20;   |

&#x20;   v

IP Geolocation Provider A

&#x20;   |

&#x20;   v

Provider B Fallback

&#x20;   |

&#x20;   v

Database Storage

&#x20;   |

&#x20;   v

Background Job: Email/Webhook



Widget Owner

&#x20;   |

&#x20;   v

Dashboard API

&#x20;   |

&#x20;   v

Submission List and Analytics



\## 4. Database Models



\### Widget



\- id

\- tenant\_id

\- name

\- widget\_type

\- title

\- button\_text

\- allowed\_domain

\- is\_active

\- created\_at

\- updated\_at



\### Submission



\- id

\- widget\_id

\- tenant\_id

\- visitor\_email

\- visitor\_name

\- message

\- ip\_address

\- country

\- city

\- status

\- idempotency\_key

\- created\_at



\## 5. API Contracts



\### Authentication and Widget Management



\- POST /auth/register

\- POST /auth/login

\- POST /widgets

\- GET /widgets

\- GET /widgets/{widget\_id}

\- PUT /widgets/{widget\_id}

\- DELETE /widgets/{widget\_id}



\### Public Widget Delivery



\- GET /public/widgets/{widget\_id}/config

\- GET /static/widget.v1.js



\### Public Submission



\- POST /public/widgets/{widget\_id}/submissions



\### Dashboard



\- GET /dashboard/submissions

\- GET /dashboard/stats



\### Health



\- GET /

\- GET /health



\## 6. Security and Reliability



\- Authentication for widget owners.

\- Tenant isolation for all private data.

\- Input validation at API boundaries.

\- CORS for external websites.

\- Rate limiting to prevent request floods.

\- Honeypot field for spam prevention.

\- IP geolocation provider fallback.

\- Email or webhook failure must not lose stored submissions.

\- Secrets are stored in environment variables.

\- Idempotency prevents duplicate processing.

\- Background jobs use retries and failure alerts.



\## 7. Explicit Non-Goal



This project will not build a full drag-and-drop form builder or a paid hosted widget marketplace. The focus is a reliable backend platform with a simple embeddable form.



\## 8. Technology Stack



\- Python 3.12

\- FastAPI

\- SQLAlchemy

\- SQLite for initial development

\- PostgreSQL for final database demonstration

\- Alembic for database migrations

\- HTML, CSS and JavaScript for the widget

\- Pytest for automated testing



