
// index.js
const express = require("express");
const app = express();
const PORT = 8000;

// Middleware to parse JSON
app.use(express.json());

// Basic route
app.get("/", (req, res) => {
  res.send("Hello, World! 🚀 Node.js server is running.");
});

// Example API route
app.post("/echo", (req, res) => {
  res.json({
    message: "You sent this data:",
    data: req.body,
  });
});

app.get("/health", (req, res) => {
  res.send("I am healthy server");
});

// Start server
app.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});
