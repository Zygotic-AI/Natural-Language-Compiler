# assert_install_local_doctor_passes

X4 noun for landmine `assert-install-local-doctor-passes.py`.

After a local install, `./nlc doctor` must PASS when skills exist only under
`<repo>/.agents/skills` and `~/.agents/skills` is empty. It must FAIL if it
still reads the home folder.
