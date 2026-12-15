# Discussion Firebase setup

The discussion page uses Firestore for persistent public posts and replies. Posting is public; deleting content is restricted by Firestore rules to the moderator account. No Firebase billing setting is changed by this repository.

## Enable moderator sign-in

1. Open the existing Firebase project in the Firebase Console.
2. In **Authentication → Sign-in method**, enable **Email/Password**.
3. In **Authentication → Users**, add the moderator account. Do not enable public account registration.
4. Copy that account's **User UID**.
5. In `firestore.rules`, replace `REPLACE_WITH_MODERATOR_UID` with the UID, then publish the rules in **Firestore Database → Rules**. Do not use “test mode” rules.
6. Add the deployed website's host to **Authentication → Settings → Authorized domains** if it is not already present.

The UID is an identifier, not a password. Firestore rules enforce the permission; the sign-in form alone is not a security boundary. Existing threads remain in the `threads` collection. New replies are stored as documents under `threads/{threadId}/replies`; legacy replies remain readable and moderator-deletable.

## Verify before reopening discussion

- While signed out, confirm that visitors can read and create a thread and reply, but cannot update or delete existing content.
- Sign in with the moderator account and confirm thread/reply deletion.
- Confirm deleting a thread also removes its saved reply documents.
- Enable Firebase App Check and monitor usage to reduce automated abuse.
- Keep an eye on the project's Firestore/Auth usage limits. The site changes do not activate paid billing. If the project is suspended or its free quota is exhausted, Firebase must be restored or replaced in the Firebase Console; frontend changes cannot reactivate it.
