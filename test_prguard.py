def login(u, p, db):
  query = f"SELECT * FROM users WHERE user='{u}' AND pass='{p}'"
  return db.execute(query)
