"""Miscellaneous tools for OpenReproLab 2026-2027 CI scripts.

Copyright (C) Institut des Géosciences de l'Environnement, Grenoble.

This program is free software: you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation, version 3.

This program is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with
this program. If not, see <https://www.gnu.org/licenses/>.

"""

import hashlib
import json
import os
import subprocess
import sys
from collections import namedtuple

VerifiedResult = namedtuple("VerifiedResult", "success feedback")


def is_iterable(obj):
    """Check whether object is iterable.

    Parameters
    ----------
    obj: any
        The object to check.

    Returns
    -------
    bool
        True if object is iterable, False otherwise.

    """
    try:
        iter(obj)
    except TypeError:
        return False
    return True


def path_of_repo(path=None):
    """Return path of Git repository containing given path.

    Parameters
    ----------
    path: str
        A path that is supposed to be located somewhere in a Git repository. If
        None, then this function returns the path of the Git repository
        containing this module.

    Returns
    -------
    str
        The path of the Git repository that contains given path.

    Notes
    -----
    Given path does not have to exist to find the corresponding Git repository.
    For example, if /home/myself/myrepo is an existing Git repository, then
    path_of_repo("/home/myself/myrepo/myfile.txt") will return
    "/home/myself/myrepo" even if myfile.txt does not exists.

    """
    abspath = os.path.abspath(__file__ if path is None else path)
    if os.path.isdir(os.path.join(abspath, ".git")):
        return abspath
    parent = os.path.dirname(abspath)
    if parent == abspath:
        msg = "Could not determine path to git repository."
        raise RuntimeError(msg)
    else:
        return path_of_repo(parent)


def run(args, **kwargs):
    """Run given command and arguments as a subprocess.

    Parameters
    ----------
    args: sequence
        The command to run and its arguments, eg. ["grep", "-v", "some text"].
    kwargs: dict
        These are passed "as is" to subprocess.run.

    Returns
    -------
    subprocess.CompletedProcess
        The result of running the command.

    Raises
    ------
    RuntimeError
        If the command returns a non-zero exit code.

    """
    out = subprocess.run(args, **kwargs)
    if out.returncode:
        msg = f"Command '{' '.join(args)}' exited with non-zero return code."
        raise RuntimeError(msg)
    return out


def run_stdout(args, **kwargs):
    """Run given command and arguments as a subprocess and return stdout.

    Parameters
    ----------
    args: sequence
        The command to run and its arguments, eg. ["grep", "-v", "some text"].
    kwargs: dict
        These are passed "as is" to subprocess.run, but cannot contain
        "capture_output" nor "text".

    Returns
    -------
    [str]
        The standard output of the command (one string per line).

    Raises
    ------
    RuntimeError
        If the command returns a non-zero exit code.

    """
    nope_list = ("capture_output", "text")
    forbidden_kwargs = list(filter(lambda kwarg: kwarg in nope_list, kwargs))
    if forbidden_kwargs:
        msg = f"Forbidden keyword argument(s): {', '.join(forbidden_kwargs)}."
        raise ValueError(msg)
    out = run(args, capture_output=True, text=True, **kwargs)
    return out.stdout[:-1].split("\n")


def print_banner(name):
    """Print a banner, typically to indicate the part of the lab being checked.

    Parameters
    ----------
    name: str
        The name of the part.

    """
    middle_line = f"# {name} #"
    around_line = "-" * (len(middle_line) - 2)
    print(f"\n#{around_line}#\n{middle_line}\n#{around_line}#\n")


class Verifier:
    """Represent and run a verification check for one part of a lab.

    Parameters
    ----------
    title: str
        The title of the part to be verified.
    functions: function or sequence of functions
        The function(s) that will be called to verify the part. These
        functions should return a VerifiedResult instance.

    """

    def __init__(self, title, functions):
        self.title = title
        if is_iterable(functions):
            self.functions = functions
        else:
            self.functions = [functions]

    def verify(self):
        """Run verification and print feedback.

        Returns
        -------
        VerifiedResult
            The outcome of the verification.

        """
        print_banner(self.title)
        results = []
        for i, function in enumerate(self.functions):
            try:
                result = function()
            except Exception as e:
                try:
                    msg = e.message
                except:
                    msg = str(e)
                msg = (
                    f'Calling the verifier function "{function.__name__}" '
                    f"failed with the following error message:\n\n {msg}"
                )
                results.append(VerifiedResult(False, msg))
            else:
                results.append(result)
        success = all(result.success for result in results)
        feedback = "\n\n--\n\n".join(
            result.feedback
            for result in results
            if result.feedback is not None and result.feedback.strip() != ""
        )
        if feedback.strip() != "":
            print(feedback)
            print("\n---\n")
        if success:
            print("Part completed successfully!")
        else:
            print("Some checks failed for this part, try again!")
        return success


def verify_lab(verifiers):
    """Run and report the verification checks for each lab part.

    This function should be called at the end of each lab script.

    Parameters
    ----------
    Verifiers: list[Verifier]
        The list of verifiers for the lab.

    """
    results = [verifier.verify() for verifier in verifiers]
    print_banner("Summary for the entire lab")
    if all(results):
        print("==> Lab completed succesfully, congratulations!")
        sys.exit(0)
    else:
        print("==> Some checks failed, keep at it!")
        sys.exit(1)


def verifier_function_is_absent(path):
    """Verifier function to check that a file or directory is absent.

    The test will pass if given path does **NOT** exist.

    Parameters
    ----------
    path: str
        Path to check (absolute or relative path).

    Returns
    -------
    VerifiedResult
        Whether the test passed or not, with feedback.

    """
    if os.path.lexists(path):
        return VerifiedResult(
            False,
            (
                f'File or directory "{path}" was found '
                "but it was expected to be absent."
            ),
        )
    return VerifiedResult(True, None)


def verifier_function_checksum(
    filepath,
    expected_hash,
    algo="sha256",
    msg_if_failed="The hashsum of the file did not match the expected one.",
):
    """Verifier function to check the hash of a file versus known value.

    Parameters
    ----------
    filepath: str
        File to check (absolute or relative path).
    expected_hash: str
        The value of the hashsum we expect the file to have.
    algo: str
        The hashing algorithm to use.
    msg_if_failed:
        Message to return if the hashsum of the file did not match the
        expected one.

    Returns
    -------
    VerifiedResult
        Whether the test passed or not, with feedback.

    """

    try:
        f = open(os.path.expanduser(filepath), mode="rb")
    except:
        return VerifiedResult(
            False,
            f'The file "{filepath}" could not be opened. It might not exist '
            "or it might be in the wrong location.",
        )
    digest = hashlib.file_digest(f, algo).hexdigest()
    try:
        f.close()
    except:
        pass
    if digest != expected_hash:
        return VerifiedResult(False, msg_if_failed)
    return VerifiedResult(True, None)


class Question:
    """Class to handle a single question, along with its multiple choices."""

    def __init__(self, question):
        """Initialize self.

        Parameters
        ----------
        question: str
            The text of the question.

        """
        self.question = question.strip()
        self.choices = []

    def add_choice(self, choice, selected):
        """Add a possible choice to self.

        Parameters
        ----------
        choice: str
            The text of the choice.
        selected: bool
            Whether the choice was selected in the questionnaire.

        """
        self.choices.append(Choice(choice, selected))

    def __repr__(self):
        """String representation of self."""
        out = f"{self.question}\n"
        if len(self.choices) > 0:
            out += "\n"
        out += "\n".join(str(choice) for choice in self.choices)
        return out + "\n"


class Choice:
    """Class that represents one of the multiple choices of a question."""

    def __init__(self, choice, selected):
        """Initialize self.

        Parameters
        ----------
        choice: str
            The text of the choice.
        selected: bool
            Whether the choice was selected in the questionnaire.

        """
        self.choice = choice.strip()
        self.selected = bool(selected)

    def __repr__(self):
        """String representation of self."""
        mark = "x" if self.selected else " "
        return f" - [{mark}] {self.choice}"


class Questionnaire:
    """Class to handle full questionnaires."""

    def __init__(self, filepath, correct_answers):
        """Initialize self by parsing a file.

        Parameters
        ----------
        filepath: str
            Path to the file containing the questionnaire.
        correct_answers: list
            The correct answers, along with hints to help students find the
            correct answers. The required format is:

            [
                ([0], "Hint for question 1"),
                ([2, 4], "Hint for question 2"),
                ...
            ]

            where the numbers are the 0-based indices of the correct choices.

        """
        self._questions = []
        with open(filepath) as f:
            lines = [line.strip() for line in f]
        counter = 1
        for i_line, line in enumerate(lines):
            if len(line) == 0:
                continue
            start_q = f"{counter}. "
            start_a = "- [ ] "
            start_s = "- [x] "
            if line.startswith(start_q):
                self._questions.append(Question(line[len(start_q) :]))
                counter += 1
            elif line.startswith(start_a):
                self._questions[-1].add_choice(line[len(start_a) :], False)
            elif line.startswith(start_s) or line.startswith(start_s.upper()):
                self._questions[-1].add_choice(line[len(start_s) :], True)
            else:
                msg = f"Could not parse line {i_line + 1}: {line}."
                raise ValueError(msg)
        if len(correct_answers) != len(self._questions):
            msg = "Incorrect number of answers."
            raise ValueError(msg)
        self._correct_answers = correct_answers

    def __repr__(self):
        """String representation of self."""
        return "\n".join(
            f"{i + 1}. {q}" for i, q in enumerate(self._questions)
        )

    def __call__(self):
        """Calling behavior for self."""
        return self.check_answers()

    def check_answers(self):
        """Check choices selected in questionnaire versus correct answers.

        Returns
        -------
        VerifiedResult
            The outcome of evaluating the questionnaire.

        """
        questionnaire_is_correct = True
        feedback = ""
        for i_question, question in enumerate(self._questions):
            correct, hint = self._correct_answers[i_question]

            if min(correct) < 0 or max(correct) > len(question.choices) - 1:
                msg = "Bad index value (too small or too large)."
                raise ValueError(msg)

            question_is_correct = True
            for i_choice, choice in enumerate(question.choices):
                if choice.selected and i_choice in correct:
                    # Correct positive answer
                    pass
                elif not choice.selected and i_choice not in correct:
                    # Correct negative answer
                    pass
                else:
                    question_is_correct = False
                    questionnaire_is_correct = False
                    break

            # Print feedback
            if i_question > 0:
                feedback += "\n\n"
            i = i_question + 1
            if question_is_correct:
                feedback += f"Answer to question {i} is correct.\n"
            else:
                feedback += f"Answer to question {i} is incorrect.\n"
                if hint is not None and len(hint.strip()) > 0:
                    feedback += f"\nHint: {hint}"

        return VerifiedResult(questionnaire_is_correct, feedback)


def parse_jupyter_notebook(filepath, no_shell_cmd=True):
    """Parse Jupyter notebook.

    Parameters
    ----------
    filepath: str
        Path to the notebook to parse.
    no_shell_cmd: bool
        If True, then the shell function calls (code lines starting with ! in
        the notebook's code cells) are not included in the code returned by
        this function.

    Returns
    -------
    dict
        Dictionary with the following keys:
         - "code": all the lines of code found in the notebook.
         - "printed": all the printed output found in the notebook.
        These are given as lists of strings (one element = one line of code or
        text). Superfluous endline characters have been removed from these
        lines.

    """
    with open(os.path.expanduser(filepath)) as f:
        notebook = json.load(f)
    code = []
    printed = []
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        code += cell["source"]
        if "outputs" not in cell:
            continue
        for out in cell["outputs"]:
            try:
                if out["name"] == "stdout" and out["output_type"] == "stream":
                    printed += out["text"]
            except:
                pass
    code = [line[:-1] if line.endswith("\n") else line for line in code]
    if no_shell_cmd:
        code = [line for line in code if not line.strip().startswith("!")]
    printed = [line[:-1] if line.endswith("\n") else line for line in printed]
    return {"code": code, "printed": printed}
