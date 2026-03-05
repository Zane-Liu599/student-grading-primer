# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
2) How you have accounted for this in your implementation


Edge case: Missing or empty "mark" field and non-integer mark values

1) Explanation
   - The frontend may submit a student without the "mark" field, or with an empty string for the mark (e.g. "").
   - The frontend may also submit non-integer values for "mark" (e.g. "N/A" or "85.5").

2) How it's handled
   - If the "mark" field is omitted or provided as an empty string, the backend treats it as null and stores None in the database. The API response will include the "mark" key with a value of null.
   - If the "mark" field is provided but cannot be converted to an integer, the API returns a 404 with an error message indicating the mark must be an integer or null. This keeps validation strict and consistent with the tests which expect int or null.
   - When computing /stats, only integer marks are considered for count/average/min/max. If no integer marks exist, /stats returns count=0, average=0, min=null, max=null.

Rationale: This approach is defensive — it accepts missing marks (useful for incomplete records) but rejects invalid types to avoid ambiguous statistics and database inconsistencies. It is also aligned with the autotest expectations.