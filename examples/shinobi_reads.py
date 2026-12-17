"""Optional local experiment against a trusted Shinobi checkout. Never run on unknown code."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch


def run(helper):
    sys.path.insert(0, str(helper.resolve()))
    import report
    import sources
    with TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        subprocess.run(["git", "init", "-q", root], check=True)
        path = root/"sample.txt"
        content = "".join(f"line {n}\n" for n in range(1, 101))
        path.write_text(content, encoding="utf-8")
        subprocess.run(["git", "-C", root, "add", "sample.txt"], check=True)
        repos = [sources.repository(root)]
        read = sources.read

        def exercise(items, candidate):
            # Scope the cache to one validation. Never reuse it across passes.
            cache = {}

            def read_once(repo, names, name):
                if (repo, name) not in cache:
                    cache[repo, name] = counter(repo, names, name)
                return cache[repo, name]

            with patch.object(sources, "read", wraps=read) as counter:
                with patch.object(sources, "read", read_once if candidate else counter):
                    result = report.check_local(repos, items)
                    return result == [path], counter.call_count

        pairs = []
        for count in (1, 4, 12):
            path.write_text(content, encoding="utf-8")
            refs = {f"L{n}": dict(sources.selection(repos, 1, path.name, n, n), kind="local")
                    for n in range(1, count+1)}
            before, after = exercise(refs, False), exercise(refs, True)
            path.write_text(content + "changed\n", encoding="utf-8")
            for candidate in (False, True):
                try:
                    exercise(refs, candidate)
                except ValueError as error:
                    if "changed" not in str(error):
                        raise
                else:
                    raise RuntimeError("Missed a changed file")
            pairs.append({"case": f"{count}-citations", "before": before[1], "after": after[1],
                          "baseline_pass": before[0], "candidate_pass": after[0]})
        return {"metric": "file_reads", "pairs": pairs}


if __name__ == "__main__":
    print(json.dumps(run(Path(sys.argv[1])), indent=2))
