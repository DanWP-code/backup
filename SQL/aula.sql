create table editora(
id serial primary key,
nome_editora varchar(100) unique not null
);
create table categoria(
id serial primary key,
nome_categoria varchar(50) unique not null
);
create table livro(
id serial primary key,
titulo varchar(150) not null,
preco_aluguel decimal(10,2) not null check (preco_aluguel >= 0)
editora_id int not null,
constraint fk_editora foreign key (editora_id) references editora(id),
categoria_id int not null,
constraint fk_categoria foreign key (categoria_id) references categoria(id),
);

insert into editora (nome_editora) values ('Companhia das Letras'), ('Pearson'), ('Rocco')
insert into categoria (nome_categoria) values ('Romance'), ('Tecnologia'), ('Fantasia')

insert into livro (titulo, preco_aluguel, editora_id, categoria_id) values ('Dom Casmurro', 5.00, 1, 1)
insert into livro (titulo, preco_aluguel, editora_id, categoria_id) values ('Banco de Dados Relacional', 12.50, 2, 2)
insert into livro (titulo, preco_aluguel, editora_id, categoria_id) values ('O Hobbit', 8.00, 3, 3)
insert into livro (titulo, preco_aluguel, editora_id, categoria_id) values ('Algoritmos e Estrutura de Dados', 10.00, 2, 2)

update livro
set preco_aluguel = 6.50
where id = 1

update editora
set nome_editora = 'Pearsons Education'
where id = 2

delete from livro
where id = 3

delete from categoria
where id = 3