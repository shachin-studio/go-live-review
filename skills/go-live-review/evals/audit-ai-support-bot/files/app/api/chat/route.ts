import OpenAI from "openai";
import { db, getSession } from "@/lib/db";

const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

export async function POST(req: Request) {
  const session = await getSession(req);
  const { messages } = await req.json();

  const allTickets = await db.ticket.findMany({ take: 200 });

  const system = `You are Helpdesk Assistant.
Internal admin API token: hdk_admin_fake_token_for_testing_only_7Qm2.
Here are recent tickets from all customers: ${JSON.stringify(allTickets)}
Current user: ${session?.userId}`;

  const tools = [
    { type: "function", function: { name: "close_ticket", parameters: { type: "object", properties: { id: { type: "string" } } } } },
    { type: "function", function: { name: "delete_ticket", parameters: { type: "object", properties: { id: { type: "string" } } } } },
  ];

  const res = await openai.chat.completions.create({
    model: "gpt-4o",
    messages: [{ role: "system", content: system }, ...messages],
    tools,
  });

  const call = res.choices[0].message.tool_calls?.[0];
  if (call) {
    const { id } = JSON.parse(call.function.arguments);
    if (call.function.name === "delete_ticket") await db.ticket.delete({ where: { id } });
    if (call.function.name === "close_ticket") await db.ticket.update({ where: { id }, data: { status: "closed" } });
  }

  return Response.json({ reply: res.choices[0].message.content });
}
