# vps-setup-toolkit

Run a read-only preflight for a local service directory.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python app.py .` before setup. If the path is missing or free space is below 1 GiB, choose an existing directory with enough capacity and run again. Exit zero means both checks passed.

## Limitations

No system changes. Permissions, network reachability and quotas need separate validation.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
