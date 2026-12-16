import { db } from '@/lib/db';

export async function GET(_req: Request, { params }: { params: { id: string } }) {
  const { data, error } = await db.from('orders').select('*').eq('id', params.id).single();
  if (error) return Response.json({ error: error.message, stack: new Error().stack }, { status: 500 });
  return Response.json(data);
}
