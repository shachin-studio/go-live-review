import Stripe from 'stripe';
import { db } from '@/lib/db';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

export async function POST(req: Request) {
  const { productId, quantity, price, userId } = await req.json();
  const { data: order } = await db.from('orders')
    .insert({ user_id: userId, product_id: productId, quantity, total: price * quantity })
    .select().single();
  const session = await stripe.checkout.sessions.create({
    mode: 'payment',
    line_items: [{ price_data: { currency: 'usd', unit_amount: Math.round(price * 100), product_data: { name: 'Chai' } }, quantity }],
    success_url: 'https://chai.example/success',
    metadata: { orderId: order.id },
  });
  return Response.json({ url: session.url });
}
