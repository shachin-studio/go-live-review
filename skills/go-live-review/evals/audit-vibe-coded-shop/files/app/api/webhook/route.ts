import { db } from '@/lib/db';

export async function POST(req: Request) {
  const event = await req.json();
  if (event.type === 'checkout.session.completed') {
    await db.from('orders').update({ status: 'paid' }).eq('id', event.data.object.metadata.orderId);
  }
  return Response.json({ received: true });
}
