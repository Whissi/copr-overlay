# Upstream ships stripped binaries without debug information.
%global debug_package %{nil}
# Preserve the original ELF sections in the vendor binaries.
%global __brp_strip_comment_note %{nil}

Name:           rar
Version:        7.30
Release:        1%{?dist}.whissi
Summary:        Command-line RAR archiver

License:        LicenseRef-RAR-EULA
URL:            https://www.rarlab.com/
Source0:        https://www.rarlab.com/rar/rarlinux-x64-%{lua:print((rpm.expand("%{version}"):gsub("%.", "")))}.tar.gz

ExclusiveArch:  x86_64

%description
RAR creates, updates and extracts RAR archives. It supports solid compression,
multi-volume archives, encryption and self-extracting archives. Continued use
after the 40-day trial period requires a license.

%package -n unrar
Summary:        Extract, list and test RAR archives

%description -n unrar
UnRAR is the command-line utility from RARLAB for extracting, listing and
testing RAR archives.

%prep
%autosetup -n rar

%build
# The Linux distribution contains prebuilt executables.

%install
install -Dpm 0755 rar unrar -t %{buildroot}%{_bindir}
install -Dpm 0644 rarfiles.lst %{buildroot}%{_sysconfdir}/rarfiles.lst
# RAR looks for the SFX module in /usr/lib even on 64-bit systems.
install -Dpm 0755 default.sfx %{buildroot}%{_prefix}/lib/default.sfx

%files
%license license.txt acknow.txt
%doc order.htm rar.txt readme.txt whatsnew.txt
%config(noreplace) %{_sysconfdir}/rarfiles.lst
%{_bindir}/rar
%{_prefix}/lib/default.sfx

%files -n unrar
%license license.txt acknow.txt
%{_bindir}/unrar

%changelog
* Mon Dec 14 2026 Thomas Deutschmann <whissi@whissi.de> - 7.30-1.whissi
- Initial package
