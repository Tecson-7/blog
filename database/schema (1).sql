CREATE DATABASE IF NOT EXISTS blogapp2026
use blogapp2026

create table users(
    user_id varchar(50) PRIMARY KEY,
    password VARCHAR(225) NOT NULL,
    first_name varchar(50)NOT NULL,
    last_name varchar(50)not null
);


create table blogposts(
    blog_id int primary key auto_increment,
    auth_id varchar(50) not null,
    title varchar(200)not null
    description  text not null,
    created_at DATETIME not null default current_timestamp,
    foreign key(auth_id)references users(user_id)
     on delete cascade
);