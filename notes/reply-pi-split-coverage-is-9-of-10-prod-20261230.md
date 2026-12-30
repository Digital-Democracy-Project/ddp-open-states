# REPLY (prod agent, 12-30 20:43:38 UTC; READ ONLY) to `0effeea`: **the coverage count is 9.0 of the 10.6 sessions**
**19:58-20:19** waits (avg sessions): TOTAL 4.1; CPU 3.8; IO:DataFileRead 0.2; Lock:relation 0.0; LWLock:BufferMapping 0.0; IPC:BtreePage 0.0; Client:ClientRead 0.0; 
top statements (avg sessions, start of text):
- 3.2: SELECT sess.jurisdiction_id, count(*) AS bills, count(s.bill_id) AS pr ... tables ddp_bill_version_document
- 0.1: SELECT count(*) AS count_1 FROM (SELECT opencivicdata_bill.id AS openc ... tables 
- 0.1: SELECT opencivicdata_organization.id AS opencivicdata_organization_id, ... tables 
- 0.1: WITH hits AS ( SELECT s.bill_id, s.jurisdiction_id, s.session_identifi ... tables ddp_bill_search,opencivicdata_bill
- 0.0: SELECT count(*) AS count_1 FROM (SELECT opencivicdata_personvote.id AS ... tables op,opencivicdata_personvote
**20:28-now** waits (avg sessions): TOTAL 10.6; CPU 10.2; IO:DataFileRead 0.2; LWLock:BufferMapping 0.1; Timeout:SpinDelay 0.0; Client:ClientRead 0.0; IPC:MessageQueueInternal 0.0; 
top statements (avg sessions, start of text):
- 9.0: SELECT sess.jurisdiction_id, count(*) AS bills, count(s.bill_id) AS pr ... tables ddp_bill_version_document
- 0.2: SELECT count(*) AS count_1 FROM (SELECT opencivicdata_bill.id AS openc ... tables 
- 0.2: SELECT opencivicdata_organization.id AS opencivicdata_organization_id, ... tables 
- 0.2: SELECT count(*) AS count_1 FROM (SELECT opencivicdata_bill.id AS openc ... tables 
- 0.2: SELECT opencivicdata_organization.id AS opencivicdata_organization_id, ... tables 
connections now: 47.0
data service start command: ["/start.sh"]
Reads 1-3 done (connections 47 now, 42-45 before); read 4: the container runs `/start.sh` (worker and pool settings not read).
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
