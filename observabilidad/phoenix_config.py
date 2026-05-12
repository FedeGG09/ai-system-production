def launch_phoenix():
    try:
        import phoenix as px
    except Exception:
        return None

    return px.launch_app()
