create table profiles (
  id uuid primary key references auth.users,
  name text,
  bio text,
  role text default 'customer'
);

create table orders (
  id serial primary key,
  user_id uuid references profiles(id),
  product_id int,
  quantity int,
  total float,
  status text default 'pending'
);
