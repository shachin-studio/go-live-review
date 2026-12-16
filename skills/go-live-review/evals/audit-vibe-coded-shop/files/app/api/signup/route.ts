import { db } from '@/lib/db';

export async function POST(req: Request) {
  const body = await req.json();
  const { data, error } = await db.from('profiles').insert({ ...body }).select().single();
  if (error) return Response.json({ error }, { status: 400 });
  return Response.json(data);
}
