## Project Overview

This project implements a URL Shortener API similar to bit.ly, built using Flask. It allows users to shorten URLs, redirect using short codes, and fetch analytics.

---

## Features Implemented

1. **POST /api/shorten**  
   Accepts a long URL, validates it, and returns a unique 6-character short code.

2. **GET /<short_code>**  
   Redirects to the original URL and tracks the number of times the short code is used.

3. **GET /api/stats/<short_code>**  
   Returns the original URL, total click count, and creation timestamp for the given short code.

---

## Technical Details

- **Storage**: Used in-memory dictionary to map short codes to original URLs and metadata.
- **Short Code Generation**: Random 6-character alphanumeric codes.
- **URL Validation**: Regular expression-based validation to ensure proper format.
- **Click Tracking**: Each redirect increments the click counter.
- **Timestamp**: `created_at` is stored in ISO format (UTC).
- **Error Handling**: Proper responses for missing fields, invalid URLs, and unknown short codes.


---

## Testing

- All core endpoints are covered using `pytest`.
- Total 5 test cases:
  - Shorten URL (valid, invalid, missing input)
  - Redirect and click tracking
  - Stats endpoint validation

✅ All tests pass successfully.

---

## AI Usage

- Used **ChatGPT** for code planning, API design, and test generation.
- All AI-assisted code was manually reviewed, tested, and customized.

---

## Future Improvements

- Add persistent storage (e.g., SQLite or Redis)
- Handle duplicate URLs with the same short code
- Add short code collision detection and retry logic
- Support URL expiration or custom short codes
