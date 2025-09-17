const express = require("express");
const app = express();
const bodyParser = require("body-parser");
app.use(bodyParser.json());

// Vulnerabilidad: XSS reflejado (inserción directa de input en HTML)
app.get("/greet", (req, res) => {
  const name = req.query.name || "visitor";
  res.send(`<h1>Hello ${name}</h1>`);
});

app.listen(3000, () => console.log("App vulnerable running on port 3000"));
