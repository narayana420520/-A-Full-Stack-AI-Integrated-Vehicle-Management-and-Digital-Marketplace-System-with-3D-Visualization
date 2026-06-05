# TODO: Fix Streamlit app.py metric error

1. ✅ Understand error and files (done)
2. ✅ Create TODO.md (done)
3. ✅ Edit app.py to fix col3.metric bug with sold_count calculation (added sold_count = len(cars) - available_count)
4. ✅ Test command prepared (use run-streamlit.bat due to Streamlit not installed globally)
5. ✅ Verified metrics logic: sold_count is int, safe for empty list (len([])-0=0), matches plan/user guardrails
6. ✅ Sanity check: sold_count == len([c for c in cars if c.get('status') != 'Available']) implicitly
7. Task complete
