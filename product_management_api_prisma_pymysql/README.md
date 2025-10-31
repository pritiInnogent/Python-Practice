# Product Management API (FastAPI + Prisma + MySQL)

## Setup Instructions

1. Create the MySQL database:
   ```sql
   CREATE DATABASE prismaproduct;
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   npm install -g prisma
   ```

3. Generate Prisma client and run migrations:
   ```bash
   npx prisma generate
   npx prisma migrate dev --name init
   ```

4. Start the FastAPI app:
   ```bash
   uvicorn app.main:app --reload
   ```
