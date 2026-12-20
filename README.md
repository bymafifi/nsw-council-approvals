# NSW Council Building Approvals (Rolling 90-Day Open Dataset)

Daily rolling 90-day counts of **Development Applications (DAs)**, **Complying Development Certificates (CDCs)**, and **Construction Certificates (CCs)** across all **128 New South Wales councils**, rebuilt every morning from the official NSW Planning Portal open data feeds.

- **Live interactive table & suburb/address lookup**: https://councilradar.com.au/council
- **Direct CSV download (updated daily)**: https://councilradar.com.au/council.csv
- **Direct JSON download (updated daily)**: https://councilradar.com.au/council.json
- **Licence**: Contains NSW Planning Portal data © State of NSW (Department of Planning, Housing and Infrastructure), licensed under [CC BY 3.0 AU](https://creativecommons.org/licenses/by/3.0/au/).

## Quick Python Example

```bash
python3 fetch.py
```

## Columns (`council.csv`)
- `council` — Official NSW council name (128 councils)
- `construction_certificates_determined` — Construction certificates determined in the rolling 90-day window
- `complying_development_certificates_approved` — Complying development certificates approved in the rolling 90-day window
- `development_applications_lodged` — Development applications lodged in the rolling 90-day window (including later rejected/withdrawn)
- `window_start`, `window_end` — Exact ISO dates of the 90-day window
- `licence`, `licence_url`, `attribution` — CC BY 3.0 AU attribution fields
