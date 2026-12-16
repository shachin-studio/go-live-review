import { db } from '@/lib/db';

export default async function Profile({ searchParams }: { searchParams: { id: string } }) {
  const { data } = await db.from('profiles').select('*').eq('id', searchParams.id).single();
  return (
    <main>
      <h1>{data?.name}</h1>
      <div dangerouslySetInnerHTML={{ __html: data?.bio }} />
      <a href="#">Edit profile</a>
    </main>
  );
}
