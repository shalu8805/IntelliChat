def get_response_instruction(response_style):

    styles = {

        "Beginner": """
        Explain concepts in very simple language.
        Use everyday examples and avoid complex terminology.
        Explain unfamiliar technical terms.
        """,

        "Balanced": """
        Provide clear and structured explanations.
        Include important details and relevant examples.
        Maintain a balance between simplicity and depth.
        """,

        "Advanced": """
        Provide technically detailed explanations.
        Include relevant technical terminology,
        algorithms, architecture and implementation details.
        """,

        "Concise": """
        Give short, direct and informative answers.
        Avoid unnecessary explanations.
        Focus only on the most important points.
        """
    }

    return styles.get(
        response_style,
        styles["Balanced"]
    )