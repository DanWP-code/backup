create table medicos(
id serial primary key,
nome varchar(100) not null ,
crm varchar(20) not null
);
create table pacientes(
id serial primary key,
nome varchar(100) not null,
cpf varchar(100) unique not null
);
create table consulta(
data date not null,
horario int not null,
medico_id int not null,
paciente_id int not null,
constraint fk_medico foreign key (medico_id) references medicos(id) on delete cascade,
constraint fk_paciente foreign key (paciente_id) references pacientes(id) on delete cascade
);