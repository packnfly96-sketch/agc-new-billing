# ---------------- Admin seeding ----------------
async def seed_admin() -> None:
    # Fixed admin credentials (Render env vars bypass)
    force_email = "admin@sdenterprises.com"
    force_password = "Admin@12345"
    force_name = "Admin"

    existing_force = await db.users.find_one({"email": force_email})
    if existing_force is None:
        await db.users.insert_one({
            "id": force_email,
            "email": force_email,
            "name": force_name,
            "role": "admin",
            "password_hash": hash_password(force_password),
            "created_at": datetime.now(timezone.utc).isoformat(),
        })
    else:
        await db.users.update_one(
            {"email": force_email},
            {"$set": {
                "password_hash": hash_password(force_password),
                "name": force_name,
                "role": "admin",
            }},
        )

    # Original env-based seeding
    email = (os.environ.get("ADMIN_EMAIL") or "").lower().strip()
    password = os.environ.get("ADMIN_PASSWORD") or ""
    name = os.environ.get("ADMIN_NAME") or "Admin"
    if not email or not password:
        return

    existing = await db.users.find_one({"email": email})
    if existing is None:
        await db.users.insert_one({
            "id": email,
            "email": email,
            "name": name,
            "role": "admin",
            "password_hash": hash_password(password),
            "created_at": datetime.now(timezone.utc).isoformat(),
        })
    else:
        if not verify_password(password, existing.get("password_hash", "")):
            await db.users.update_one(
                {"email": email},
                {"$set": {"password_hash": hash_password(password), "name": name}},
            )
