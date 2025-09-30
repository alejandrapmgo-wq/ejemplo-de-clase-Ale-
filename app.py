import random
import streamlit as st

st.set_page_config(page_title="Ecuaciones de 1er grado", page_icon="🧮")

st.title("🧮 Resolución de ecuaciones de primer grado")
st.write(
    "Ingresa el valor de **x** que resuelve la ecuación. Solo se aceptan **enteros**.\n"
    "Pulsa **Verificar** para comprobar tu respuesta o **Nueva ecuación** para generar otra."
)

# -------------------------------
# Helpers
# -------------------------------

def format_term(coeff: int, var: str = "x") -> str:
    """Devuelve el término como string con signo, ocultando 1x -> x y -1x -> -x."""
    if coeff == 0:
        return "0"
    sign = "+" if coeff > 0 else "-"
    abs_c = abs(coeff)
    if abs_c == 1:
        term = var
    else:
        term = f"{abs_c}{var}"
    return f" {sign} {term}"


def format_const(c: int) -> str:
    sign = "+" if c >= 0 else "-"
    return f" {sign} {abs(c)}"


def render_equation(a: int, b: int, c: int) -> str:
    # Build left side a*x + b
    left = ""
    # a*x
    if a != 0:
        # first term: don't show leading '+'
        if abs(a) == 1:
            left += ("-x" if a < 0 else "x")
        else:
            left += f"{a}x"
    else:
        left += "0"
    # + b
    if b != 0:
        left += (f" + {b}" if b > 0 else f" - {abs(b)}")
    return f"{left} = {c}"


def new_equation():
    """Genera a, b, c para que x tenga solución entera."""
    # solución entera objetivo
    x_sol = random.randint(-20, 20)
    # coeficiente a distinto de 0
    a = random.choice([i for i in range(-10, 11) if i not in (0,)])
    # término independiente b
    b = random.randint(-30, 30)
    # Calcula c para que la solución sea x_sol: a*x + b = c
    c = a * x_sol + b
    st.session_state.eq = {"a": a, "b": b, "c": c, "x": x_sol}


# -------------------------------
# Estado inicial
# -------------------------------
if "eq" not in st.session_state:
    new_equation()

# -------------------------------
# Sidebar
# -------------------------------
with st.sidebar:
    st.header("⚙️ Opciones")
    rng_col1, rng_col2 = st.columns(2)
    with rng_col1:
        step = st.number_input("Paso para x", value=1, min_value=1, max_value=10, step=1, help="Solo afecta el control de entrada.")
    with rng_col2:
        show_answer = st.toggle("Mostrar solución", value=False)
    if st.button("Nueva ecuación", use_container_width=True):
        new_equation()

# -------------------------------
# Cuerpo principal
# -------------------------------
A = st.session_state.eq["a"]
B = st.session_state.eq["b"]
C = st.session_state.eq["c"]
X = st.session_state.eq["x"]

st.subheader("Ecuación")
st.markdown(f"### {render_equation(A, B, C)}")

if show_answer:
    st.info(f"Solución (x): **{X}**")

# Entrada del usuario (solo enteros)
user_x = st.number_input("Tu respuesta (valor entero de x)", value=0, step=int(step))

# Botón verificar
if st.button("Verificar", type="primary"):
    if int(user_x) == X:
        st.success("¡Correcto! 🎉")
        st.balloons()
    else:
        st.error("Respuesta incorrecta. Intenta de nuevo o genera otra ecuación.")
        with st.expander("💡 Pista"):
            st.write("Lleva todos los términos con x a un lado y constantes al otro. Recuerda: x = (c - b) / a.")

st.caption("Hecho con ❤️ en Streamlit. by IA Científica del Sur")
