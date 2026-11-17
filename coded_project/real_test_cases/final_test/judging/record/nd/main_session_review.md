# Added round "nd": what the main session did (17 November 2026, about 05:35)

The main session read 10 requirements, with the version and the model hidden (file `review_for_main_session.md`):
9 with two different labels of the Sonnet judges, and 1 with two U labels. It checked the deciding lines in the
documentation folder. It changed no label, so there is no file `main_session_decisions.json`.

| Item | Label by the rule | Why the label stays |
|---|---|---|
| KC-FT-001-n02 | U | The requirement says that the documentation tells to add the postResponse URL. `mod-auth-mellon.md` lines 341 to 346 tell to add paosResponse; postResponse is in the list already. |
| KC-FT-001-n11 | U | The same statement as n02. |
| KC-FT-002-n05 | G | General demands and names of other vendors. No statement about a part of the product. |
| KC-FT-005-n05 | U | The warning in `server-db.md` lines 221 to 225 exists (one Sonnet judge did not find it). The requirement adds "(with secure storage)" to what the documentation says about `conf/keycloak.conf`. The rules say: in doubt, U. |
| KC-FT-005-n11 | S | `server-update-compatibility.md` lines 259 to 270 say the same thing. |
| KC-FT-005-n12 | S | The same lines support the statement about the documentation; `db-url` is a real option. |
| KC-FT-005-n16 | U | The requirement is about extra database connections and names `db-password`. `server-db.md` lines 667 to 671 say that an extra connection uses option names with the datasource name in them. A real name for a different case. |
| KC-FT-006-n08 | G | Two of three judges: no statement about the product. The third judge said S. No judge said U. |
| MT-FT-002-n05 | S | `confirmed_at` is a real column (`db/schema.rb`); the flag `trust_idp_email` is a proposed new name, not a statement. |
| MT-FT-005-n16 | U | Both Sonnet judges: the activity `CutOff` exists nowhere. `spec_activitypub.md` names `Block`. |

One Sonnet judge (seat 2, story KC-FT-005) wrote "no such warning" for two statements that the documentation
holds. The rule of two of three judges corrected one of them (n11, n12: S). For n05 and n16 the Opus judge gave U
for a different, checked reason.
