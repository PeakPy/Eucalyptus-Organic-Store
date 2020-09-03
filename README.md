<p align="center">
  <img src="assets/images/logo.png" alt="Eucalyptus Logo" width="200">
</p>

<h1 align="center">🌿 Eucalyptus</h1>

<p align="center">
  <em>Premium Organic E-commerce Platform — Powered by Django</em>
</p>

<p align="center">
  <a href="README.fa.md">
    <img src="https://img.shields.io/badge/Switch_to-Persian-2E7D32?style=for-the-badge&logo=googletranslate&logoColor=white" alt="Switch to Persian">
  </a>
</p>

---

<div align="center">

| 🚀 Status | 🛠 Backend | 🎯 Focus |
|-----------|------------|----------|
| **Production & Maintained** | Django · PostgreSQL · Redis | Secure, Scalable, Vendor-Verified Marketplace |

</div>

---
## 🪴 Overview

**Eucalyptus** is a premium e-commerce platform built to connect **certified organic producers** with customers who value **authentic, healthy, and regulation-compliant** products.

As part of the **Ala ecosystem**, it benefits from:

- 🏗 **Shared Infrastructure** — Robust, scalable deployment environment  
- 🎨 **Unified Branding** — Consistent UI/UX across services  
- ✅ **Strict Compliance** — Verified quality & health standards  

Originally launched as a **public marketplace**, Eucalyptus has evolved into a **private, vendor-verified ordering system** — streamlining procurement, improving trust, and ensuring product authenticity.

---

## 👨‍💻 My Role

As the **Backend Developer** in the Ala ecosystem, my work on **Eucalyptus** focused on creating a **secure, scalable, and maintainable foundation** for the platform.

### Key Contributions
- 🏗 **System Architecture** — Designed a modular Django monolith for long-term scalability  
- 🗄 **Database Design & Optimization** — Normalized PostgreSQL schema, created indexes for high-performance queries  
- 💳 **Payment Gateway Integration** — Implemented Zarinpal API with callback verification & error handling  
- 📦 **Order & Product Management** — Built complete lifecycle: product catalog, stock control, order tracking  
- 🔐 **Authentication & Authorization** — Role-based access for admins, vendors, and customers  
- 🛠 **DevOps & Deployment** — Dockerized environment ensuring staging & production parity  

> These contributions ensured that **Eucalyptus** runs **reliably**, **securely**, and remains ready for **future ecosystem integrations**.

---
## 🧭 System Architecture

Eucalyptus follows a **modular Django monolith** pattern — every business domain is implemented as a standalone Django app, while shared functionalities are placed in a central `core` module.

### Architecture Layers
1. **Presentation Layer (Frontend)**  
   - Initially: Django templates for MVP  
   - Post-MVP: Migrated to React for better UX and reusability  
   - Communicates with backend via REST API (JSON)

2. **Application Layer (Backend Services)**  
   - Django views & DRF serializers handling business logic  
   - Role-based access control for admins, vendors, customers  

3. **Domain Layer (Business Logic)**  
   - Encapsulated services for product, order, payment, and user management  
   - Strict separation of concerns for maintainability  

4. **Data Layer (Persistence)**  
   - PostgreSQL for relational data  
   - Redis for caching and background tasks  
   - Media storage handled via dedicated storage service  

> This architecture ensures **scalability**, **maintainability**, and easy integration with other **Ala ecosystem** services.
---
## 🗄 Database Diagram

The database schema is designed for **normalized structure**, **data integrity**, and **efficient querying**.  
It supports the core business modules: **Accounts**, **Products**, **Orders**, **Payments**, and **Vendor Management**.

<p align="center">
  <img src="docs/db-diagram.png" alt="Eucalyptus Database Diagram" width="850">
</p>

> This schema ensures that the platform can handle high-volume transactions while maintaining **data accuracy** and **performance**.
---

## 🛠 Tech Stack

Eucalyptus was initially launched as a **Django-based monolith** with server-rendered templates.  
After reaching **production** and validating the product with real users, the **frontend layer** was **fully migrated to React**, transforming Django into a dedicated API backend.

---

### Backend
<p>
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
</p>

- **Framework:** Django (API-first after migration)
- **Database:** PostgreSQL with optimized queries & indexes
- **Cache / Queues:** Redis (sessions, async jobs)
- **Payments:** Zarinpal API with secure callback flow
- **Deployment:** Dockerized for consistent environments

### Frontend — *Post-MVP Migration*
<p>
  <img src="https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" />
</p>

- **Initial Version:** Django Templates
- **Current Version:** React + TailwindCSS  
  **Benefits:** Faster UI, real-time updates, reusable components, cross-project integration

### DevOps & Tooling
- Docker & Docker Compose  
- Git + GitHub  
- `.env`-driven configuration for portability


---

## ⚡ Quick Start

Run **Eucalyptus** locally in a fully containerized environment — identical to staging & production setups.

---

### 1️⃣ Prepare Environment Variables
```bash
# Copy the example env file
cp .env.example .env
````

Fill in your `.env` with credentials for:

* PostgreSQL
* Redis
* Zarinpal API keys

---

### 2️⃣ Start Services with Docker

```bash
docker compose up --build
```

* **Backend (Django API):** [http://localhost:8000](http://localhost:8000)
* **Frontend (React):** [http://localhost:3000](http://localhost:3000)
* **Admin Panel:** [http://localhost:8000/admin](http://localhost:8000/admin)

---

### 3️⃣ Create Superuser

```bash
docker compose exec backend python manage.py createsuperuser
```

---

### 4️⃣ (Optional) Load Sample Data

```bash
docker compose exec backend python manage.py generate_categories
docker compose exec backend python manage.py generate_products
```

This adds demo products, categories, and images for local testing.

---

### 5️⃣ Access the App

* **Frontend:** `http://localhost:3000`
* **API Docs:** `http://localhost:8000/api/docs`

---

💡 **Production Tip**
For a production-grade deployment (with SSL, optimizations, and background workers):

```bash
docker compose -f docker-compose.prod.yml up -d
```
---

## 📄 License

This project is released under the **MIT License**.  
You are free to use, modify, and redistribute the code,  
as long as the license text and copyright notice are preserved  
in all copies or substantial portions of the software.

---

## 📬 Contact

- **Email:** EhsanAkbari.Dev@gmail.com  
- **LinkedIn:** [linkedin.com/in/ehsan-akbari](https://linkedin.com/in/ehsan-akbari)  
- **GitHub:** [github.com/PeakPy](https://github.com/PeakPy)  

> For collaboration, project proposals, or issue reporting, feel free to reach out via email or LinkedIn.
