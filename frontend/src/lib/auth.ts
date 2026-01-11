// frontend/lib/auth.ts
import { betterAuth } from "better-auth"
import { jwt } from "better-auth/plugins"

export const auth = betterAuth({
    // ..
    plugins: [
        jwt({
            jwt: {
                issuer: "your-app-name", // Important for verification
                expiresIn: "7d",
            }
        })
    ]
})