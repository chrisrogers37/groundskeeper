# Claude sign-in from another device

The computer being signed in and the device the user can operate may differ. A
browser-control timeout does not rule out Claude's native sign-in from a second
device. Establish the available phone or browser route before disrupting the
target session. A permission or safety refusal still holds the affected action.

## Before signing out

- Identify the saved account and login profile separately for Claude Code and
  Claude Desktop. The app and a terminal can hold different accounts, and two
  accounts can show the same display name. If an email belongs to more than
  one Claude account, identify which organization or personal account the
  user wants before switching.
- For a terminal account change, check foreground sessions as well as any
  supported native background session list. On macOS,
  `ps -axo pid,ppid,tty,stat,comm` can show an executable as bare `claude` or as
  an absolute path. Include both and distinguish app-bundled Claude Code from
  terminal-owned processes. A process match establishes presence. Its live
  account, credential sharing and activity require their own evidence.
- If a session can be disrupted, read back the recovery checkpoint described
  in the Accounts skill. Record who can operate the target prompt, where the
  user can open the link, and how to verify each surface. Keep existing processes
  intact unless exact-session recovery requires an authorized restart.

## Claude Code in the terminal

1. Check installed `claude auth login --help` and `claude auth status` on the
   target profile. Use native logout if the requested switch requires it.
2. Start the supported login on the target. Claude Code 2.1.335 supported
   `claude auth login --claudeai --email new@example.invalid` for a Claude
   subscription. Retain the exact live process or terminal handle.
3. If automatic browser sign-in is unavailable, use the official login URL
   printed by that attempt. Give the exact URL privately to the user to open on
   their device. The sign-in page may show a code for the terminal. Keep the
   terminal open at **Paste code here** and use the complete code, including any
   `#` and following characters. A renewed attempt has its own URL and code.
4. After completion, run fresh `claude auth status` on the same profile and
   compare the complete email with the requested identity. When the request
   identifies an organization or personal account, confirm that selection
   from available native account information. Report saved login independently
   of the account verified for already-running sessions.

[Claude Code troubleshooting for remote OAuth login](https://code.claude.com/docs/en/troubleshoot-install#oauth-login-fails-in-wsl2-ssh-or-containers)

## Claude Desktop

1. For a same-email account switch, use the app's account picker if it offers
   the requested account, then verify the selection in step 4. If a relog is
   needed, use the app's **Log out** and **Continue with email** controls with
   the requested address. On the observed Mac the sign-in screen first offered
   **Get started**.
2. Ask the user to open the newest Claude sign-in email on their device. When
   Claude shows a verification code, open **Enter verification code** in the
   target app that sent the email. This is a separate challenge from Claude
   Code's terminal authorization.
3. Confirm that the exact field received the input before submitting. If the
   field stayed empty after paste or reports that a code is required, use the
   supported native typing control and read back the field state without
   echoing the code. If submission has an unknown result, check the current
   prompt and account before retrying.
4. Verify the complete email and, where relevant, the selected organization or
   personal account in the desktop account menu. Record whether the prior
   conversation is accessible under the selected account. If both surfaces
   were switched, recheck the terminal after the Desktop switch.

[Claude account login on a different device](https://support.claude.com/en/articles/13189465-log-in-to-your-claude-account)

## Keep the challenges separate

The user handles passwords, upstream MFA and personal consent in the provider
UI. Prefer direct entry by the user into the target prompt. When the host
explicitly permits assistance with one-time sign-in codes, request only the
provider-issued code for the exact observed prompt and submit it there. Label
the pending surface if both are in flight. Keep live links, code values and
credential material out of notes, receipts and diagnostic output.

For an expired or rejected challenge, read the native state before deciding
whether to renew it. Retire only your own obsolete login attempt once its state
is known. Hold dependent work if the observed identity differs from the request
or the requested organization or personal account remains unverified. Report
what each surface showed and what is still unknown.
