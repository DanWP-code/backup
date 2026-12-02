create table instrutores(
id serial primary key,
nome varchar(100) not null,
email varchar(100) not null
);
create table cursos(
id serial primary key,
titulo varchar(100) not null,
instrutor_id int not null,
constraint fk_instrutor foreign key (instrutor_id) references instrutores(id) on delete cascade
);
create table modulos(
id serial primary key,
nome varchar(100) not null,
curso_id int not null,
constraint fk_curso foreign key (curso_id) references cursos(id) on delete cascade
);
create table aulas(
id serial primary key,
titulo varchar(100) not null,
duracao varchar(100) not null,
modulo_id int not null,
constraint fk_modulo foreign key (modulo_id) references modulos(id) on delete cascade
);