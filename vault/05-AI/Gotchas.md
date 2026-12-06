# Gotchas
Known traps in this project/Roblox. Add as discovered.
- Server vs client: never trust client for currency/damage; validate on server.
- Anchored/CanCollide defaults when generating parts.
- Use DataStore pcall + retry.
