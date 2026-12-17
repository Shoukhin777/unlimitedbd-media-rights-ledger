# UnlimitedBD Media Rights Ledger

Created and owned by Shoukhin.

Check whether each declared video, image, music or voice asset has explicit usage evidence for the planned distribution scope.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "scope": "public-commercial",
  "as_of": "2026-01-01T00:00:00Z",
  "assets": [
    {
      "id": "image-1",
      "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
      "evidence_id": "license-record-1",
      "scopes": [
        "public-commercial"
      ],
      "expires_at": null,
      "attribution_required": true,
      "attribution": "Example creator"
    }
  ]
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Administrative evidence checklist, not legal advice or proof of ownership. Does not determine fair use, validate licenses or scrape third-party assets.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#MediaRights #Licensing #AssetManagement #VideoPublishing #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
