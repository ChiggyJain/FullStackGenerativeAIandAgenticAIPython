
import express, { Request, Response } from "express";
import postgres from "postgres";

const app = express();
const PORT = 3000;

// Connect to Postgres (using docker-compose credentials)
const sql = postgres("postgres://postgres:postgres@postgres:5432/postgres");

// Middleware
app.use(express.json());

// Default route
app.get("/", async (req: Request, res: Response) => {
  try {
    const result = await sql`SELECT NOW()`;
    res.json({ message: "Hello from Node.js + TypeScript + Express!", time: result[0].now });
  } catch (err) {
    console.error("Database error:", err);
    res.status(500).json({ error: "Database connection failed" });
  }
});


/*
app.get("/", (req: Request, res: Response) => {
  res.send("✅ Hello from Node.js + TypeScript + Express!");
});
*/

// Greet route
app.post("/greet", (req: Request, res: Response) => {
  const { name } = req.body;
  res.json({ message: `Hello, ${name || "Guest"}!` });
});

// Start server
app.listen(PORT, () => {
  console.log(`🚀 Server is running at http://localhost:${PORT}`);
});
