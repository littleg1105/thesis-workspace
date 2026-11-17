# Review by the main session (run x3_gitlab_search, round j1), made with the versions hidden

Read: the 21 requirements with two different Sonnet labels and the 8 requirements with two U labels. The statements on which the judges did not agree about a fact were checked in the documentation folder.

Disputed (21). The final label is the label of two of the three judges in 20 cases. In one case (GL-US-006-q03) the three labels differ, and the main session decided G (see main_session_decisions.json).
- Facts checked by the main session: "GitLab recommends configuring access tokens ... and OAuth 2.0 tokens to control access" is in security_hardening_nist_800_53.md:694-697 (GL-US-006-q23 and q26: S); "Creation or deletion of personal, project, and group access tokens" is in security_responding_to_security_incidents.md:79 (GL-US-006-q12: S); "The following roles have privileged functions beyond standard user access: Maintainer, Owner" is in security_dedicated_for_government_secure_config_guide.md:236-241 (GL-US-008-q30: S). In each of these cases one Sonnet judge did not find the line, and the Opus judge found it.
- GL-US-001-q25 U: restrictions of SSH keys at the level of a group are in no documentation file (two of three judges).

Two U labels (8), each kept as U:
- GL-US-002-q02 ('success' is not a state of a status check; the documentation gives pending, passed, failed), GL-US-002-q03 and q35 (no setting 'Allow Developers to Merge'), GL-US-002-q11 (no setting 'allow delete'), GL-US-002-q25 (the flag name differs from 'Remove all approvals when a commit is added'), GL-US-005-q36 (the variables resource has no 'index' action), GL-US-008-q25 ('the most restrictive applies' is said for two-factor authentication, not for roles), GL-US-008-q01 (the documentation gives the reason 'limit the impact' for tokens, not for accounts; both judges marked doubt, rule 10 gives U).
