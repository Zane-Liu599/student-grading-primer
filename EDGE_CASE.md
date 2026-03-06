# Edge case: mark out of range (less than 0 or greater than 100)
1) Description
- A client may submit an integer mark that is outside a reasonable range (for example -5 or 150). The primer does not define an explicit valid range for marks.

2) Handling
- If a mark is provided and is an integer but not in the range [0, 100], the server returns 404 with the message "mark must be between 0 and 100". This applies to both POST /students and PUT /students/{id}.

3) Reasoning
- Enforcing a reasonable range prevents data corruption and ensures statistics (average, min, max) remain meaningful. If future requirements change, the range check can be adjusted.