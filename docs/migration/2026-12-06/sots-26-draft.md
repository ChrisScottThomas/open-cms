# Destination issue draft: SOTS 26: Prevent browser autofill and autocomplete suggestions on personal data fields

Status: unpublished; consult mapping and destination tracker before creating.

Imported requirement from [source issue #35](https://github.com/enkaypeter/quick-capture/issues/35).
Original author: LewisAguirregoicoa.

**Why:**

When users enter personal data into the system's forms, the browser remembers what was typed and offers it as a suggestion the next time a similar field is used. On shared devices this means personal information (such as a phone number) can be displayed when viewing another record, and be incorrectly entered.

**AC1:** Previous entered values are not suggested on personal data fields
Given I have previously saved a record with personal data AND I am creating or editing a different record
When I select a field and start typing
Then I will not see a list of previously entered values within the field

**AC2:** Saved browser contact details are not offered on personal data fields
Given my browser has contact or address detail saved And I am creating or editing a record
When I select a field and start typing
Then no field on the form is automatically completed by the browser

**Exceptions:**
1. Do not apply to login page. Users will still want to save and auto complete login.
2. Do not remove any saved data from the users browser.






## Migration attribution and claim

Lazygeniusbilal claimed this work in the [source discussion](https://github.com/enkaypeter/quick-capture/issues/35#issuecomment-7392668053).
This summary preserves attribution; it is not a comment posted by the claimant.
Verify assignee access before assigning, and retain the source discussion link.
Apply `needs-triage` initially; assess scope and dependencies before readiness.
The historical sprint deadlines above do not establish abandonment.
