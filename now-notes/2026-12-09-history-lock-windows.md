Status: The history write lock now retries on Windows when the lock folder is briefly in use by another writer, so concurrent writers no longer fail there.
Changed: engine/records.py (History.transaction retries on a Windows access-denied error from the lock folder).
Next: Confirm the Windows job in CI is green on main.
North Star check (2026-12-09): holds.
