import express from "express";
import type { Request, Response } from "express";

const latest: Record<string, number> = { "40012345": 472345 };
const app = express();

app.get("/readings/latest", (req: Request, res: Response) => {
  const account = String(req.query.account ?? "40012345");
  const litres: number = latest[account];
  res.json({
    account_number: account,
    register_litres: litres,
    register_m3: `${Math.floor(litres / 1000)}.${String(litres % 1000).padStart(3, "0")}`,
    runtime: "Node.js",
  });
});

app.listen(8080, () => console.log("listening on 8080"));
