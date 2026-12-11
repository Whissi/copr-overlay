Name:           perl-Test-Nginx
Version:        0.32
Release:        1%{?dist}.whissi
Summary:        Data-driven test framework for nginx modules and applications

License:        BSD-3-Clause
URL:            https://metacpan.org/release/Test-Nginx
Source0:        https://cpan.metacpan.org/authors/id/A/AG/AGENT/Test-Nginx-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter
BuildRequires:  perl(Carp)
BuildRequires:  perl(Cwd)
BuildRequires:  perl(Digest::MD5)
BuildRequires:  perl(Digest::SHA)
BuildRequires:  perl(Encode)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Fcntl)
BuildRequires:  perl(File::Find)
BuildRequires:  perl(File::Path)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(File::Temp)
BuildRequires:  perl(Filter::Util::Call)
BuildRequires:  perl(HTTP::Response)
BuildRequires:  perl(IO::Select)
BuildRequires:  perl(IO::Socket)
BuildRequires:  perl(IO::Socket::INET)
BuildRequires:  perl(IO::Socket::UNIX)
BuildRequires:  perl(IPC::Run)
BuildRequires:  perl(JSON::PP)
BuildRequires:  perl(LWP::UserAgent)
BuildRequires:  perl(List::MoreUtils)
BuildRequires:  perl(List::Util)
BuildRequires:  perl(Module::Install)
BuildRequires:  perl(Module::Install::AutoInstall)
BuildRequires:  perl(Module::Install::Repository)
BuildRequires:  perl(Module::Install::TestBase)
BuildRequires:  perl(POSIX)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(Test::Base)
BuildRequires:  perl(Test::Harness)
BuildRequires:  perl(Test::LongString)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(Test::Pod)
BuildRequires:  perl(Text::Diff)
BuildRequires:  perl(Time::HiRes)
BuildRequires:  perl(URI::Escape)
BuildRequires:  perl(base)
BuildRequires:  perl(lib)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)
# Loaded on demand by Test::Nginx::Util; not detected by the Perl generator.
Requires:       perl(IPC::Run)

%description
Test::Nginx provides a data-driven framework for testing nginx C modules and
nginx/OpenResty-based libraries and applications. It manages test server
instances and checks HTTP requests and responses using Perl test tools.

%prep
%autosetup -n Test-Nginx-%{version}
# Use Fedora's Module::Install instead of the bundled build helpers.
rm -rf inc

%build
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%make_build

%install
%make_install
%{_fixperms} %{buildroot}/*

%check
make test

%files
%license README.md
%doc Changes
%{perl_vendorlib}/Test/Nginx.pm
%{perl_vendorlib}/Test/Nginx/
%{_mandir}/man3/Test::Nginx*.3*

%changelog
* Fri Dec 11 2026 Thomas Deutschmann <whissi@whissi.de> - 0.32-1.whissi
- Initial package
