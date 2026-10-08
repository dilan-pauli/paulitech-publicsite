{ pkgs, lib, config, inputs, ... }:

{
  # https://devenv.sh/packages/
  packages = with pkgs; [
    git
  ];

  # https://devenv.sh/languages/
  languages.javascript = {
    enable = true;
    package = pkgs.nodejs_22;
    npm = {
      enable = true;
      install.enable = true;
    };
  };

  languages.typescript.enable = true;

  # https://devenv.sh/processes/
  processes.dev.exec = "npm run dev";

  # https://devenv.sh/scripts/
  scripts = {
    dev.exec = "npm run dev";
    build.exec = "npm run build";
    preview.exec = "npm run preview";
    check.exec = "npm run astro check";
  };

  enterShell = ''
    echo "=========================================================="
    echo "  🚀 PauliTech Public Site (Astro + Tailwind CSS)        "
    echo "=========================================================="
    echo "  Node : $(node -v)"
    echo "  npm  : $(npm -v)"
    echo ""
    echo "  Commands:"
    echo "    npm run dev      - Start Astro dev server (localhost:4321)"
    echo "    npm run build    - Build production static site to ./dist"
    echo "    npm run preview  - Preview production build locally"
    echo "    npm run astro    - Run Astro CLI directly"
    echo "    devenv up        - Run dev server as a managed process"
    echo "=========================================================="
  '';

  tasks."devenv:enterTest".exec = ''
    echo "Testing PauliTech development environment..."
    node --version
    npm --version
    npm run build
  '';
}
