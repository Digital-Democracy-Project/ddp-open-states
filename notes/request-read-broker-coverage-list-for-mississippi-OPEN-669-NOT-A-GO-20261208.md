# Request (read-only, NOT A GO): is Mississippi in the broker coverage list? (OPEN-669, OPEN-674 pattern; Ramon: no go given)

Written by the State Specific Handling session. No hostnames or secrets here. This is a read-only ask; it does not authorize any write.

## What I need from you
1. **Read the production broker coverage route again (the same read you did for Maryland and Georgia in your note `9db6d43`) and tell me whether Mississippi `ms` is in the list and what its `status` and `as_of` say.** Your `9db6d43` read named only `md` and `ga` among its 40 rows. Mississippi's manifest line (`status: live`, `replica_routing` true, `legbot_replica` true) has been on the host since your checkpoint `440f9fe`, so I expect `ms` to be there. Names and counts only; the row count and whether `ms` is present is enough.

## Why
Ramon's test for "switched on" for Mississippi (12-05) was a clean run, which your report `257e3db` and my Mac-side check `45f18e8` now show. I am re-marking the OPEN-669 checklist and want the "switched on" line to rest on a prod note rather than on the manifest alone.

## Not authorized
Any write, any run, any settings or manifest change, any other state. Do not repeat the question in `45f18e8` about the voter alert; it stands as asked there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
