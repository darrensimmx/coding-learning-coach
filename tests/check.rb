require "fileutils"
require "open3"
require "tmpdir"
require "yaml"

ROOT = File.expand_path("..", __dir__)
INSTALLER = File.join(ROOT, "scripts/install.sh")
SKILLS = %w[coding-learning-coach btw-side-chat].freeze

def assert(condition, message)
  abort message unless condition
end

def contents(directory)
  Dir.glob("**/*", File::FNM_DOTMATCH, base: directory).to_h do |path|
    absolute = File.join(directory, path)
    [path, File.file?(absolute) ? File.binread(absolute) : nil]
  end
end

def check_installation(destination, selected)
  assert(Dir.children(destination).sort == selected.sort, "Unexpected entries in #{destination}")
  selected.each do |skill|
    source = File.join(ROOT, "skills", skill)
    target = File.join(destination, skill)
    assert(contents(source) == contents(target), "Installed #{skill} differs from its source")
  end
end

def run_installer(home, *arguments, success: true, directory: ROOT, installer: INSTALLER)
  output, status = Open3.capture2e({ "HOME" => home }, installer, *arguments, chdir: directory)
  assert(status.success? == success, "Unexpected exit status for #{arguments.inspect}\n#{output}")
  output
end

SKILLS.each do |skill|
  directory = File.join(ROOT, "skills", skill)
  path = File.join(directory, "SKILL.md")
  frontmatter = File.read(path).match(/\A---\r?\n(.*?)\r?\n---\r?\n/m)
  assert(frontmatter, "#{path} is missing YAML frontmatter")
  metadata = YAML.safe_load(frontmatter[1])
  assert(metadata.is_a?(Hash) && metadata["name"] == skill, "#{path} has the wrong skill name")
  description = metadata["description"]
  assert(description.is_a?(String) && !description.strip.empty?, "#{path} needs a description")
  assert(description.length <= 1024, "#{path} description exceeds 1024 characters")

  Dir.glob(File.join(directory, "**/*.md")).each do |markdown|
    File.read(markdown).scan(/(?:`|\()(references\/[^\s`#)]+)(?=[`#)])/).flatten.each do |reference|
      resolved = File.expand_path(reference, File.dirname(markdown))
      assert(resolved.start_with?(directory + "/") && File.file?(resolved), "#{markdown} has a broken reference to #{reference}")
    end
  end
end

feedback = File.read(File.join(ROOT, "commands/feedback.md"))
assert(YAML.safe_load(feedback.split("---", 3)[1])["description"], "Missing feedback command description")

Dir.mktmpdir("skill-install-test") do |temporary|
  home = File.join(temporary, "home")
  default = File.join(home, ".claude/skills")
  run_installer(home)
  check_installation(default, SKILLS)
  rerun = run_installer(home)
  assert(SKILLS.all? { |skill| rerun.include?("Already installed #{skill}") }, "Default rerun should reuse both skills")
  check_installation(default, SKILLS)

  SKILLS.each do |skill|
    destination = "separate #{skill}"
    run_installer(home, "--dest", destination, skill, directory: temporary)
    check_installation(File.join(temporary, destination), [skill])
  end

  destination = File.join(temporary, "selected skills")
  run_installer(home, "--dest", destination, *SKILLS.reverse)
  check_installation(destination, SKILLS)

  conflicting = File.join(temporary, "conflicting skills")
  target = File.join(conflicting, SKILLS.last)
  FileUtils.mkdir_p(target)
  existing_file = File.join(target, "SKILL.md")
  File.write(existing_file, "customized install\n")
  output = run_installer(home, "--dest", conflicting, success: false)
  assert(output.include?("Existing installation differs"), "Expected a diagnostic for a conflicting install")
  assert(Dir.children(conflicting) == [SKILLS.last], "A conflict should leave other skills uninstalled")
  assert(File.read(existing_file) == "customized install\n", "Installer changed a conflicting skill")

  invalid = File.join(temporary, "invalid arguments")
  run_installer(home, "--dest", invalid, SKILLS.first, "unknown-skill", success: false)
  assert(!File.exist?(invalid), "Invalid skill arguments created a destination")
  run_installer(home, "--dest", success: false)

  fixture = File.join(temporary, "installer fixture")
  FileUtils.mkdir_p(File.join(fixture, "scripts"))
  FileUtils.cp(INSTALLER, File.join(fixture, "scripts"), preserve: true)
  FileUtils.cp_r(File.join(ROOT, "skills"), fixture)
  source = File.join(fixture, "skills", SKILLS.first)
  source_link = File.join(temporary, "source link")
  File.symlink(source, source_link)
  [source, source_link].each do |source_path|
    recursive = File.join(source_path, "recursive install")
    output = run_installer(home, "--dest", recursive, SKILLS.first, success: false,
                           installer: File.join(fixture, "scripts/install.sh"))
    assert(output.include?("Cannot install inside a skill source"), "Expected a diagnostic for a recursive install")
    assert(!File.exist?(recursive), "A recursive install created a destination inside the source")
  end
end

puts "Skill metadata, references, and installer checks passed."
