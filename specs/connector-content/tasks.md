# CONN-LUCERNA-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US2] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R002 Surface completeness.
- [x] T003 [US3] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R003 Text search only.
- [x] T004 [US4] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R004 The pack extends only the core ontology.
- [x] T005 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R005 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T006 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R006 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T007 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R007 Declare the reference edge of the search result source on the shared citation contract and bind the tests.
- [ ] T008 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R008 Search tier operator agent.
- [ ] T009 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R009 Search administrator agent: create, tune, alias, roll over and retire indexes and apply access policy.
- [ ] T010 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R010 Search analyst agent: find indexed knowledge-graph content with lexical search.
- [ ] T011 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R011 The connector declares what it provides to the core.
- [ ] T012 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R012 One generation of index, search, pipeline and policy tools: serve only the `opensearch_` tools and bind the test.
- [ ] T013 [US1] CONN-LUCERNA-MCP-CONNECTOR-CONTENT-R016 Every hand-written tool states its effect: read, write or destructive.
