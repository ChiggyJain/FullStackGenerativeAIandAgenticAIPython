"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
const express_1 = __importDefault(require("express"));
const app = (0, express_1.default)();
const PORT = 3000;
// Middleware to parse JSON
app.use(express_1.default.json());
// Routes
app.get("/", (req, res) => {
    res.send("Hello from Node.js + TypeScript + Express!");
});
app.post("/greet", (req, res) => {
    const { name } = req.body;
    res.json({ message: `Hello, ${name || "Guest"}!` });
});
// Start server
app.listen(PORT, () => {
    console.log(`🚀 Server is running at http://localhost:${PORT}`);
});
