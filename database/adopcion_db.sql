--
-- PostgreSQL database dump
--

\restrict AHbdhcxMxSJwet9gwAs1c8e66BEd1hYkE9yCNyETncPPxnewCeak5dXrA7hUPb5

-- Dumped from database version 18.4
-- Dumped by pg_dump version 18.4

-- Started on 2026-12-08 16:35:42

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 231 (class 1259 OID 18187)
-- Name: adopciones; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.adopciones (
    id integer NOT NULL,
    usuario_id integer NOT NULL,
    mascota_id integer NOT NULL,
    motivo text NOT NULL,
    compromiso_cuidado boolean NOT NULL,
    compromiso_esterilizacion boolean NOT NULL,
    fecha_solicitud timestamp without time zone,
    estado character varying(20) NOT NULL
);


--
-- TOC entry 230 (class 1259 OID 18186)
-- Name: adopciones_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.adopciones_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4991 (class 0 OID 0)
-- Dependencies: 230
-- Name: adopciones_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.adopciones_id_seq OWNED BY public.adopciones.id;


--
-- TOC entry 219 (class 1259 OID 18099)
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


--
-- TOC entry 221 (class 1259 OID 18106)
-- Name: especies; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.especies (
    id integer NOT NULL,
    nombre character varying(30) NOT NULL
);


--
-- TOC entry 220 (class 1259 OID 18105)
-- Name: especies_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.especies_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4992 (class 0 OID 0)
-- Dependencies: 220
-- Name: especies_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.especies_id_seq OWNED BY public.especies.id;


--
-- TOC entry 233 (class 1259 OID 18213)
-- Name: mascota_vacunas; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.mascota_vacunas (
    id integer NOT NULL,
    mascota_id integer NOT NULL,
    vacuna_id integer NOT NULL,
    fecha_aplicacion date
);


--
-- TOC entry 232 (class 1259 OID 18212)
-- Name: mascota_vacunas_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.mascota_vacunas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4993 (class 0 OID 0)
-- Dependencies: 232
-- Name: mascota_vacunas_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.mascota_vacunas_id_seq OWNED BY public.mascota_vacunas.id;


--
-- TOC entry 227 (class 1259 OID 18139)
-- Name: mascotas; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.mascotas (
    id integer NOT NULL,
    especie_id integer NOT NULL,
    codigo character varying(20) NOT NULL,
    nombre character varying(60) NOT NULL,
    sexo character varying(10) NOT NULL,
    edad character varying(30),
    descripcion text,
    foto_url character varying(200),
    esta_esterilizado boolean NOT NULL,
    estado character varying(20) NOT NULL
);


--
-- TOC entry 226 (class 1259 OID 18138)
-- Name: mascotas_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.mascotas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4994 (class 0 OID 0)
-- Dependencies: 226
-- Name: mascotas_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.mascotas_id_seq OWNED BY public.mascotas.id;


--
-- TOC entry 223 (class 1259 OID 18117)
-- Name: roles; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.roles (
    id integer NOT NULL,
    nombre character varying(30) NOT NULL,
    descripcion character varying(120)
);


--
-- TOC entry 222 (class 1259 OID 18116)
-- Name: roles_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.roles_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4995 (class 0 OID 0)
-- Dependencies: 222
-- Name: roles_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.roles_id_seq OWNED BY public.roles.id;


--
-- TOC entry 235 (class 1259 OID 18233)
-- Name: seguimientos; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.seguimientos (
    id integer NOT NULL,
    adopcion_id integer NOT NULL,
    mes_numero integer NOT NULL,
    fecha_programada date,
    fecha_revision date,
    observaciones text,
    aprobado boolean NOT NULL
);


--
-- TOC entry 234 (class 1259 OID 18232)
-- Name: seguimientos_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.seguimientos_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4996 (class 0 OID 0)
-- Dependencies: 234
-- Name: seguimientos_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.seguimientos_id_seq OWNED BY public.seguimientos.id;


--
-- TOC entry 229 (class 1259 OID 18162)
-- Name: usuarios; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.usuarios (
    id integer NOT NULL,
    rol_id integer NOT NULL,
    nombre_completo character varying(120) NOT NULL,
    ci character varying(20) NOT NULL,
    email character varying(120) NOT NULL,
    password_hash character varying(255) NOT NULL,
    telefono character varying(20),
    direccion text,
    activo boolean NOT NULL,
    fecha_registro timestamp without time zone
);


--
-- TOC entry 228 (class 1259 OID 18161)
-- Name: usuarios_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.usuarios_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4997 (class 0 OID 0)
-- Dependencies: 228
-- Name: usuarios_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.usuarios_id_seq OWNED BY public.usuarios.id;


--
-- TOC entry 225 (class 1259 OID 18128)
-- Name: vacunas; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.vacunas (
    id integer NOT NULL,
    nombre character varying(60) NOT NULL,
    descripcion character varying(150)
);


--
-- TOC entry 224 (class 1259 OID 18127)
-- Name: vacunas_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.vacunas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4998 (class 0 OID 0)
-- Dependencies: 224
-- Name: vacunas_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.vacunas_id_seq OWNED BY public.vacunas.id;


--
-- TOC entry 4799 (class 2604 OID 18190)
-- Name: adopciones id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adopciones ALTER COLUMN id SET DEFAULT nextval('public.adopciones_id_seq'::regclass);


--
-- TOC entry 4794 (class 2604 OID 18109)
-- Name: especies id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.especies ALTER COLUMN id SET DEFAULT nextval('public.especies_id_seq'::regclass);


--
-- TOC entry 4800 (class 2604 OID 18216)
-- Name: mascota_vacunas id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascota_vacunas ALTER COLUMN id SET DEFAULT nextval('public.mascota_vacunas_id_seq'::regclass);


--
-- TOC entry 4797 (class 2604 OID 18142)
-- Name: mascotas id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascotas ALTER COLUMN id SET DEFAULT nextval('public.mascotas_id_seq'::regclass);


--
-- TOC entry 4795 (class 2604 OID 18120)
-- Name: roles id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.roles ALTER COLUMN id SET DEFAULT nextval('public.roles_id_seq'::regclass);


--
-- TOC entry 4801 (class 2604 OID 18236)
-- Name: seguimientos id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.seguimientos ALTER COLUMN id SET DEFAULT nextval('public.seguimientos_id_seq'::regclass);


--
-- TOC entry 4798 (class 2604 OID 18165)
-- Name: usuarios id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios ALTER COLUMN id SET DEFAULT nextval('public.usuarios_id_seq'::regclass);


--
-- TOC entry 4796 (class 2604 OID 18131)
-- Name: vacunas id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.vacunas ALTER COLUMN id SET DEFAULT nextval('public.vacunas_id_seq'::regclass);


--
-- TOC entry 4827 (class 2606 OID 18201)
-- Name: adopciones adopciones_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adopciones
    ADD CONSTRAINT adopciones_pkey PRIMARY KEY (id);


--
-- TOC entry 4803 (class 2606 OID 18104)
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- TOC entry 4805 (class 2606 OID 18115)
-- Name: especies especies_nombre_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.especies
    ADD CONSTRAINT especies_nombre_key UNIQUE (nombre);


--
-- TOC entry 4807 (class 2606 OID 18113)
-- Name: especies especies_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.especies
    ADD CONSTRAINT especies_pkey PRIMARY KEY (id);


--
-- TOC entry 4829 (class 2606 OID 18221)
-- Name: mascota_vacunas mascota_vacunas_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascota_vacunas
    ADD CONSTRAINT mascota_vacunas_pkey PRIMARY KEY (id);


--
-- TOC entry 4817 (class 2606 OID 18155)
-- Name: mascotas mascotas_codigo_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascotas
    ADD CONSTRAINT mascotas_codigo_key UNIQUE (codigo);


--
-- TOC entry 4819 (class 2606 OID 18153)
-- Name: mascotas mascotas_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascotas
    ADD CONSTRAINT mascotas_pkey PRIMARY KEY (id);


--
-- TOC entry 4809 (class 2606 OID 18126)
-- Name: roles roles_nombre_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_nombre_key UNIQUE (nombre);


--
-- TOC entry 4811 (class 2606 OID 18124)
-- Name: roles roles_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_pkey PRIMARY KEY (id);


--
-- TOC entry 4831 (class 2606 OID 18244)
-- Name: seguimientos seguimientos_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.seguimientos
    ADD CONSTRAINT seguimientos_pkey PRIMARY KEY (id);


--
-- TOC entry 4821 (class 2606 OID 18178)
-- Name: usuarios usuarios_ci_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_ci_key UNIQUE (ci);


--
-- TOC entry 4823 (class 2606 OID 18180)
-- Name: usuarios usuarios_email_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_email_key UNIQUE (email);


--
-- TOC entry 4825 (class 2606 OID 18176)
-- Name: usuarios usuarios_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_pkey PRIMARY KEY (id);


--
-- TOC entry 4813 (class 2606 OID 18137)
-- Name: vacunas vacunas_nombre_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.vacunas
    ADD CONSTRAINT vacunas_nombre_key UNIQUE (nombre);


--
-- TOC entry 4815 (class 2606 OID 18135)
-- Name: vacunas vacunas_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.vacunas
    ADD CONSTRAINT vacunas_pkey PRIMARY KEY (id);


--
-- TOC entry 4834 (class 2606 OID 18202)
-- Name: adopciones adopciones_mascota_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adopciones
    ADD CONSTRAINT adopciones_mascota_id_fkey FOREIGN KEY (mascota_id) REFERENCES public.mascotas(id);


--
-- TOC entry 4835 (class 2606 OID 18207)
-- Name: adopciones adopciones_usuario_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adopciones
    ADD CONSTRAINT adopciones_usuario_id_fkey FOREIGN KEY (usuario_id) REFERENCES public.usuarios(id);


--
-- TOC entry 4836 (class 2606 OID 18222)
-- Name: mascota_vacunas mascota_vacunas_mascota_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascota_vacunas
    ADD CONSTRAINT mascota_vacunas_mascota_id_fkey FOREIGN KEY (mascota_id) REFERENCES public.mascotas(id);


--
-- TOC entry 4837 (class 2606 OID 18227)
-- Name: mascota_vacunas mascota_vacunas_vacuna_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascota_vacunas
    ADD CONSTRAINT mascota_vacunas_vacuna_id_fkey FOREIGN KEY (vacuna_id) REFERENCES public.vacunas(id);


--
-- TOC entry 4832 (class 2606 OID 18156)
-- Name: mascotas mascotas_especie_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.mascotas
    ADD CONSTRAINT mascotas_especie_id_fkey FOREIGN KEY (especie_id) REFERENCES public.especies(id);


--
-- TOC entry 4838 (class 2606 OID 18245)
-- Name: seguimientos seguimientos_adopcion_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.seguimientos
    ADD CONSTRAINT seguimientos_adopcion_id_fkey FOREIGN KEY (adopcion_id) REFERENCES public.adopciones(id);


--
-- TOC entry 4833 (class 2606 OID 18181)
-- Name: usuarios usuarios_rol_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_rol_id_fkey FOREIGN KEY (rol_id) REFERENCES public.roles(id);


-- Completed on 2026-12-08 16:35:43

--
-- PostgreSQL database dump complete
--

\unrestrict AHbdhcxMxSJwet9gwAs1c8e66BEd1hYkE9yCNyETncPPxnewCeak5dXrA7hUPb5

