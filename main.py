import os
import re
import sys

import requests  # noqa We are just importing this to prove the dependency installed correctly
import semver
from github_action_utils import set_output


class VersionLogicError(ValueError):
    pass


def parse_previous_full_tag(value):
    # an empty release list used to reach us as "" or as jq's "null"
    if value is None or value.strip() in ("", "null"):
        return None
    return semver.VersionInfo.parse(value.strip()[1:])


def get_previous_tag(current_tag, previous_full_tag=None):
    # cut initial v from input
    current_tag = current_tag[1:]
    # override: if current is 5.0.0-beta1, set previous_full_tag to 4.6.20
    if current_tag == "5.0.0-beta1":
        previous_full_tag = "v4.6.20"

    major, minor, patch, prerelease, _ = semver.VersionInfo.parse(
        current_tag
    )
    pft = parse_previous_full_tag(previous_full_tag)
    # first release of a new major (X.0.0 or its pre-releases): compare with
    # the latest full release of an earlier major, e.g. 6.0.0 with 5.0.11
    new_major = not minor and not patch
    pft_from_earlier_major = pft is not None and pft.major < major

    if prerelease:
        type, number = re.match(
            r'(?P<type>alpha|beta|rc)(?P<number>\d+)', prerelease
        ).groups()
        if type in ['alpha', 'beta'] and number == '1':
            if patch:
                # if it's patch compare with last released patch
                previous_tag = semver.format_version(major, minor, patch - 1)
            elif new_major:
                if not pft_from_earlier_major:
                    raise VersionLogicError(
                        f"v{current_tag} is the first pre-release of a new "
                        "major version: prevFullTag must be the latest full "
                        "release of an earlier major "
                        f"(got {previous_full_tag!r})"
                    )
                previous_tag = str(pft)
            else:
                # compare 3.3.0-beta1 with 3.2.0
                pft_ver = list(pft) if pft else [major, minor - 1, 0]
                previous_tag = semver.format_version(pft_ver[0], pft_ver[1], 0)
        elif type == 'rc' and number == '1':
            # compare 3.3.0-rc1 with 3.3.0-beta1
            previous_tag = semver.format_version(
                major, minor, patch, 'beta1'
            )
        else:
            previous_tag = semver.format_version(
                major, minor, patch, f"{type}{int(number) - 1}"
            )
    elif new_major:
        if pft_from_earlier_major:
            previous_tag = str(pft)
        else:
            previous_tag = semver.format_version(major - 1, 0, 0)
    elif not patch:
        previous_tag = semver.format_version(major, minor - 1, 0)
    else:
        previous_tag = semver.format_version(major, minor, patch - 1)

    return f"v{previous_tag}"


def main():
    try:
        previous_tag = get_previous_tag(
            os.environ["INPUT_CURRENTTAG"], os.environ.get("INPUT_PREVFULLTAG")
        )
    except VersionLogicError as e:
        print(f"::error::{e}")
        sys.exit(1)

    set_output("previousTag", previous_tag)


if __name__ == "__main__":
    main()
