try:
    import brain_core.planner
    print("✅ brain_core.planner imported")
    import actions.controller
    print("✅ actions.controller imported")
    import security_core.permissions
    print("✅ security_core.permissions imported")
    import vision
    print("✅ vision imported")
    print("✅ All modules imported successfully.")
except Exception as e:
    print(f"❌ Import failed: {e}")
