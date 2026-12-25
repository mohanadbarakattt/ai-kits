---
name: ship-an-installer
description: Use when an app is ready to be packaged for other people's Windows computers. Covers the installer, signing and warnings, large downloads, updates and the checks before release.
---

# Ship an installer

1. **Install for one user,** in their own folder, so no administrator password is needed. Bundle your own tools inside the app's folder. Never install them for the whole system.
2. **Keep the first download small.** Fetch large optional parts, such as AI models, on first use, and show their size first.
3. **Trust no download.** Store the expected size and SHA-256 of every part. Throw away what does not match. Continue after a lost connection.
4. **Decide about signing early,** because it can take weeks. Without a signature Windows warns strongly.

| Route | Expect |
|---|---|
| Unsigned | A blocking warning. For private tests only |
| Certificate from a seller | A yearly cost and an identity check. Warnings can still show until the app has a reputation |
| Microsoft's signing service | A monthly fee. Check that your country and account type are allowed |
| Microsoft Store | Microsoft signs it. Check the store's rules on payments |

   Read [Microsoft's comparison](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options) for today's rules. Do not tell customers to switch off protection.
5. **Updates:** a small test group first, then everyone. Never while the person is working. Keep a way back to the last version.
6. **Uninstall** removes the app and leaves people's own projects. Ask before deleting them.
7. **Licence keys:** check online once, then work offline. Sign the answer so it cannot be edited. The shop's secret key stays on your server.

## Before release
- Installed and used on a computer that has never seen it (`test-like-a-stranger`).
- Licences checked and notices included (`check-licences`).
- No keys, test accounts or personal paths in the package. Unpack it and search.
- You bought it yourself, used the key, and got a refund.
- The page says which Windows, how much memory and how much space, from tests and not from guesses.
