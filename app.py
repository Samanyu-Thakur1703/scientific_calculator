

import streamlit as st
from calculator import safe_evaluate, evaluate_percentage, format_history_entry
from styles import CALCULATOR_CSS


st.set_page_config(
    page_title="Scientific Calculator",
    page_icon="💡✅👍",
    layout="centered",
    initial_sidebar_state="collapsed",
)


st.markdown(CALCULATOR_CSS, unsafe_allow_html=True)


def init_state() -> None:
    defaults = {
        "expression":     "",  
        "display":        "0", 
        "result":         "",   
        "history":        [],   
        "just_evaluated": False,
        "angle_mode":     "DEG",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


def handle_number(value: str) -> None:
    if st.session_state.just_evaluated:

        st.session_state.expression = ""
        st.session_state.just_evaluated = False

    st.session_state.expression += value
    st.session_state.display = st.session_state.expression


def handle_operator(op: str) -> None:

    if st.session_state.just_evaluated:
        
        st.session_state.expression = st.session_state.result
        st.session_state.just_evaluated = False


    expr = st.session_state.expression
    if expr and expr[-1] in "+-×÷^":
        st.session_state.expression = expr[:-1] + op
    else:
        st.session_state.expression += op

    st.session_state.display = st.session_state.expression


def handle_scientific(func: str) -> None:
    if st.session_state.just_evaluated and st.session_state.result:

        st.session_state.expression = f"{func}({st.session_state.result})"
        st.session_state.just_evaluated = False
    else:
        st.session_state.expression += f"{func}("

    st.session_state.display = st.session_state.expression


def handle_evaluate() -> None:

    expr = st.session_state.expression.strip()
    if not expr:
        return


    open_count  = expr.count("(")
    close_count = expr.count(")")
    expr += ")" * (open_count - close_count)

    result = safe_evaluate(expr)

    st.session_state.result         = result
    st.session_state.display        = result
    st.session_state.just_evaluated = True

   
    if not result.startswith("Error"):
        entry = format_history_entry(st.session_state.expression, result)
        st.session_state.history.insert(0, entry)   

        st.session_state.history = st.session_state.history[:50]


def handle_clear() -> None:

    st.session_state.expression     = ""
    st.session_state.display        = "0"
    st.session_state.result         = ""
    st.session_state.just_evaluated = False


def handle_clear_entry() -> None:
    
    if st.session_state.just_evaluated:
        handle_clear()
        return

    expr = st.session_state.expression
    if expr:
        
        import re
        match = re.search(r"[a-z]+\($", expr)
        if match:
            st.session_state.expression = expr[:match.start()]
        else:
            st.session_state.expression = expr[:-1]

    st.session_state.display = st.session_state.expression or "0"


def handle_negate() -> None:
    
    expr = st.session_state.expression
    if not expr:
        return

    if expr.startswith("-"):
        st.session_state.expression = expr[1:]
    else:
        st.session_state.expression = "-" + expr

    st.session_state.display = st.session_state.expression


def handle_percentage() -> None:
    
    expr = st.session_state.expression
    if not expr:
        return

    result = evaluate_percentage(expr + "%")
    st.session_state.result         = result
    st.session_state.display        = result
    st.session_state.just_evaluated = True

    if not result.startswith("Error"):
        entry = format_history_entry(expr + "%", result)
        st.session_state.history.insert(0, entry)
        st.session_state.history = st.session_state.history[:50]


def handle_parenthesis(paren: str) -> None:
    if st.session_state.just_evaluated:
        st.session_state.just_evaluated = False
        if paren == "(":
            st.session_state.expression = ""

    st.session_state.expression += paren
    st.session_state.display = st.session_state.expression


def handle_constant(value: str, symbol: str) -> None:
    if st.session_state.just_evaluated:
        st.session_state.expression     = ""
        st.session_state.just_evaluated = False

    st.session_state.expression += symbol
    st.session_state.display = st.session_state.expression


def use_history_result(result: str) -> None:
    st.session_state.expression     = result
    st.session_state.display        = result
    st.session_state.just_evaluated = False



st.markdown(
    '<h1 class="calc-title">🧮 Scientific Calculator</h1>',
    unsafe_allow_html=True,
)
st.markdown(
    '<p class="calc-subtitle">Powered by Python · Streamlit</p>',
    unsafe_allow_html=True,
)

# ── Two-column layout: Calculator | History ──────────────────
calc_col, hist_col = st.columns([3, 2], gap="large")


# ════════════════════════════════════════════════════════════
# LEFT COLUMN — Calculator
# ════════════════════════════════════════════════════════════
with calc_col:

    # ── Display Screen ────────────────────────────────────────
    expression_display = st.session_state.expression or ""
    result_display     = st.session_state.display

    is_error    = str(result_display).startswith("Error")
    result_class = "display-result error" if is_error else "display-result"

    st.markdown(
        f"""
        <div class="display-container">
            <div class="display-expression">{expression_display or "&nbsp;"}</div>
            <div class="{result_class}">{result_display}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Mode Selection (DEG / RAD) ────────────────────────────
    mode_col, spacer = st.columns([1, 2])
    with mode_col:
        st.session_state.angle_mode = st.radio(
            "Angle",
            ["DEG", "RAD"],
            horizontal=True,
            label_visibility="collapsed",
        )

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ════════════════════════════════════════════════════════
    # SCIENTIFIC FUNCTION BUTTONS  (Row 1 & 2)
    # ════════════════════════════════════════════════════════
    sci_row1 = st.columns(5)
    sci_functions_row1 = [
        ("sin",  "sin"),
        ("cos",  "cos"),
        ("tan",  "tan"),
        ("log",  "log"),
        ("ln",   "ln"),
    ]

    for col, (label, func) in zip(sci_row1, sci_functions_row1):
        with col:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button(label, key=f"sci_{func}"):
                handle_scientific(func)
            st.markdown("</div>", unsafe_allow_html=True)

    sci_row2 = st.columns(5)
    sci_functions_row2 = [
        ("√",    "sqrt"),
        ("∛",    "cbrt"),
        ("x²",   "**2)_special"),    # handled separately
        ("xʸ",   "^"),               # power operator
        ("x!",   "fact"),
    ]

    for col, (label, func) in zip(sci_row2, sci_functions_row2):
        with col:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)

            if func == "**2)_special":
                # Square: wrap current expression
                if st.button(label, key="sci_square"):
                    expr = st.session_state.expression
                    if expr:
                        st.session_state.expression = f"({expr})**2"
                        st.session_state.display = st.session_state.expression

            elif func == "^":
                # Power operator
                if st.button(label, key="sci_power"):
                    handle_operator("^")

            else:
                if st.button(label, key=f"sci_{func}"):
                    handle_scientific(func)

            st.markdown("</div>", unsafe_allow_html=True)

    # Row 3 — Extra scientific
    sci_row3 = st.columns(5)
    sci_functions_row3 = [
        ("asin", "asin"),
        ("acos", "acos"),
        ("atan", "atan"),
        ("π",    "_pi"),
        ("e",    "_e"),
    ]

    for col, (label, func) in zip(sci_row3, sci_functions_row3):
        with col:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)

            if func == "_pi":
                if st.button(label, key="const_pi"):
                    handle_constant(str(3.141592653589793), "π")
            elif func == "_e":
                if st.button(label, key="const_e"):
                    handle_constant(str(2.718281828459045), "e")
            else:
                if st.button(label, key=f"sci_{func}"):
                    handle_scientific(func)

            st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)


    rowA = st.columns(5)
    controls = [
        ("AC",  "clear",      "clear-btn"),
        ("⌫",   "ce",         "action-btn"),
        ("±",   "negate",     "action-btn"),
        ("%",   "percent",    "action-btn"),
        ("÷",   "op_div",     "op-btn"),
    ]

    btn_actions = {
        "clear":   handle_clear,
        "ce":      handle_clear_entry,
        "negate":  handle_negate,
        "percent": handle_percentage,
    }

    for col, (label, key, css_class) in zip(rowA, controls):
        with col:
            st.markdown(f'<div class="{css_class}">', unsafe_allow_html=True)
            if st.button(label, key=f"btn_{key}"):
                if key in btn_actions:
                    btn_actions[key]()
                elif key == "op_div":
                    handle_operator("÷")
            st.markdown("</div>", unsafe_allow_html=True)


    rowB = st.columns(5)
    row_b_data = [
        ("7", "num_7", "num-btn"),
        ("8", "num_8", "num-btn"),
        ("9", "num_9", "num-btn"),
        ("×", "op_mul", "op-btn"),
        ("(", "paren_open", "action-btn"),
    ]
    for col, (label, key, css_class) in zip(rowB, row_b_data):
        with col:
            st.markdown(f'<div class="{css_class}">', unsafe_allow_html=True)
            if st.button(label, key=f"btn_{key}"):
                if label.isdigit():
                    handle_number(label)
                elif label == "×":
                    handle_operator("×")
                elif label == "(":
                    handle_parenthesis("(")
            st.markdown("</div>", unsafe_allow_html=True)


    rowC = st.columns(5)
    row_c_data = [
        ("4", "num_4", "num-btn"),
        ("5", "num_5", "num-btn"),
        ("6", "num_6", "num-btn"),
        ("−", "op_sub", "op-btn"),
        (")", "paren_close", "action-btn"),
    ]
    for col, (label, key, css_class) in zip(rowC, row_c_data):
        with col:
            st.markdown(f'<div class="{css_class}">', unsafe_allow_html=True)
            if st.button(label, key=f"btn_{key}"):
                if label.isdigit():
                    handle_number(label)
                elif label == "−":
                    handle_operator("-")
                elif label == ")":
                    handle_parenthesis(")")
            st.markdown("</div>", unsafe_allow_html=True)

    
    rowD = st.columns(5)
    row_d_data = [
        ("1", "num_1", "num-btn"),
        ("2", "num_2", "num-btn"),
        ("3", "num_3", "num-btn"),
        ("+", "op_add", "op-btn"),
        ("log₂", "sci_log2", "sci-btn"),
    ]
    for col, (label, key, css_class) in zip(rowD, row_d_data):
        with col:
            st.markdown(f'<div class="{css_class}">', unsafe_allow_html=True)
            if st.button(label, key=f"btn_{key}"):
                if label.isdigit():
                    handle_number(label)
                elif label == "+":
                    handle_operator("+")
                elif key == "sci_log2":
                    handle_scientific("log2")
            st.markdown("</div>", unsafe_allow_html=True)

    
    rowE = st.columns([2, 1, 2])   

    with rowE[0]:
        st.markdown('<div class="num-btn">', unsafe_allow_html=True)
        if st.button("0", key="btn_num_0", use_container_width=True):
            handle_number("0")
        st.markdown("</div>", unsafe_allow_html=True)

    with rowE[1]:
        st.markdown('<div class="num-btn">', unsafe_allow_html=True)
        if st.button(".", key="btn_dot", use_container_width=True):
            handle_number(".")
        st.markdown("</div>", unsafe_allow_html=True)

    with rowE[2]:
        st.markdown('<div class="eq-btn">', unsafe_allow_html=True)
        if st.button("=", key="btn_equals", use_container_width=True):
            handle_evaluate()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        "<p style='text-align:center; color:#374151; font-size:0.75rem; "
        "margin-top:12px;'>💡 You can also type directly in History panel</p>",
        unsafe_allow_html=True,
    )



with hist_col:

    st.markdown(
        "<h3 style='color:#a78bfa; font-size:1.1rem; "
        "margin-bottom:12px;'>📋 History</h3>",
        unsafe_allow_html=True,
    )


    with st.expander("⌨️ Type Expression", expanded=False):
        typed_expr = st.text_input(
            "Expression",
            placeholder="e.g. sin(30) + log(100)",
            label_visibility="collapsed",
        )
        col_eval, col_load = st.columns(2)

        with col_eval:
            if st.button("Evaluate", key="eval_typed", use_container_width=True):
                if typed_expr:
                    st.session_state.expression = typed_expr
                    handle_evaluate()

        with col_load:
            if st.button("Load", key="load_typed", use_container_width=True):
                if typed_expr:
                    st.session_state.expression = typed_expr
                    st.session_state.display    = typed_expr
                    st.session_state.just_evaluated = False

    
    if st.session_state.history:
        if st.button("🗑️ Clear History", key="clear_hist", use_container_width=True):
            st.session_state.history = []

    
    st.markdown('<div class="history-container">', unsafe_allow_html=True)

    if not st.session_state.history:
        st.markdown(
            "<p style='color:#374151; text-align:center; "
            "font-size:0.85rem; padding:20px;'>"
            "No calculations yet.<br>Start typing!</p>",
            unsafe_allow_html=True,
        )
    else:
        for i, entry in enumerate(st.session_state.history):
            st.markdown(
                f"""
                <div class="history-entry">
                    <div class="history-expr">{entry['expression']}</div>
                    <div class="history-result">= {entry['result']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            
            if st.button(
                f"↩ Use {entry['result']}",
                key=f"hist_use_{i}",
                use_container_width=True,
            ):
                use_history_result(entry["result"])

    st.markdown("</div>", unsafe_allow_html=True)

    