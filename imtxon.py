# -- create table if not exists users(
# -- id serial primary key,
# -- full_name varchar(100),
# -- email varchar(100),
# -- password text,
# -- created_at timestamp
# -- );
#
#
# -- create table if not exists books(
# -- id serial primary key,
# -- title varchar(150),
# -- author_id integer references authors(author_id),
# -- description text,
# -- published_year integer,
# -- genre_id integer references genres(genre_id),
# -- created_at timestamp
# -- );
#
#
# -- create table if not exists authors(
# -- id serial primary key,
# -- full_name varchar(100),
# -- country varchar(100)
# -- );
#
#
# -- create table if not exists genres(
# -- id serial primary key,
# -- name varchar(50)
# -- );
#
#
# -- create table if not exists comments(
# -- id serial primary key,
# -- user_id integer references users(user_id),
# -- book_id integer references books(book_id),
# -- content text,
# -- created_at timestamp
# -- );
#
#
#
# -- insert into users (full_name, email, password, created_at) values
# -- ('Xushvaqtova Sevinch', 'xushvaqtovasevinch106@gmail.com', 'sevinch0009', '2026-01-09'),
# -- ('Omonboyeva Dilafruz', 'dilafruzomonboyeva0908@gmail.com', 'dilafruz0908', '2026-01-02');
#
#
# -- insert into books (title, author_id, description, published_year, genre_id, created_at) values
# -- ('Omon qolish', 1, 'hayotdagi muammolarni yechish haqida', 2024, 1, '2024-10-11'),
# -- ('Ohing Allohga omonat', 2, 'hayotda yashash haqida', 2023, 2, '2023-02-20');
#
#
# -- insert into authors(full_name, country) values
# -- ('Alla Berken', 'Australia'),
# -- ('Namozali Muhammad', 'Qozoq');
#
# -- insert into comments(user_id, book_id, content, created_at) values
# -- (1, 2, 'hammasi yaxshi yoqdi menga', '2026-10-20'),
# -- (2, 1, 'unchalik yaxshimas sayoz fikrlangan', '2026-05-09');
#
# -- insert into genres(name) values
# -- ('detektiv'),
# -- ('Diniy');
#
#
# -- 1.Har bir country bo‘yicha nechta muallif borligini chiqaring
#
# -- select country, count(*) from authors
# -- group by country;
#
#
# -- 2.Kitob yozmagan mualliflarni chiqaring
#
# -- select a.id, a.full_name from author
# -- left join books b on a.id = b.author_id
# -- where b.id is not null;
#
#
# -- 3.Har bir foydalanuvchi nechta komment yozganini chiqaring
#
# -- select u.id, u.full_name, count(c.id) from users
# -- left join comments c on u.id = c.user_id
# -- group by u.id, u.full_name;
#
#
# -- 4.Har bir muallif yozgan kitoblar sonini chiqaring
#
# -- select author_id, count(book_id) author
# -- group by author_id;
#
