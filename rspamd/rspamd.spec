# Private libraries are implementation details, not system library providers.
%global __provides_exclude_from ^%{_libdir}/rspamd/.*\.so.*$
%global __requires_exclude ^librspamd-.*\.so.*$

Name:           rspamd
Version:        4.3.5
Release:        1%{?dist}.whissi
Summary:        Fast, modular spam filtering system
License:        Apache-2.0 AND BSD-1-Clause AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND CC0-1.0 AND ISC AND LGPL-3.0-only AND MIT AND MPL-2.0 AND Zlib AND LicenseRef-Fedora-Public-Domain
URL:            https://rspamd.com
Source0:        https://github.com/rspamd/rspamd/archive/%{version}/rspamd-%{version}.tar.gz
Source1:        rspamd.sysusers
Source2:        rspamd.logrotate
Source3:        sources.sha256
Source4:        web-licenses.txt
# Full license text from https://www.gnu.org/licenses/gpl-3.0.txt
Source5:        gpl-3.0.txt
Source100:      https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.js#/bootstrap.bundle.js
Source101:      https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.css#/bootstrap.css
Source102:      https://cdn.jsdelivr.net/npm/codejar@5.0.0/dist/codejar.js#/codejar.js
Source103:      https://cdn.jsdelivr.net/npm/codejar-linenumbers@1.0.1/es/index.js#/codejar-linenumbers.js
Source104:      https://cdn.jsdelivr.net/npm/d3@7.9.2/dist/d3.js#/d3.js
Source105:      https://raw.githubusercontent.com/moisseev/d3evolution/2.1.0/d3evolution.js#/d3evolution.js
Source106:      https://raw.githubusercontent.com/moisseev/rspamd-D3Pie/1.2.0/d3pie.js#/d3pie.js
Source107:      https://cdn.jsdelivr.net/npm/nprogress@0.2.0/nprogress.js#/nprogress.js
Source108:      https://cdn.jsdelivr.net/npm/requirejs@2.3.8/require.js#/require.js
Source109:      https://cdn.jsdelivr.net/npm/tabulator-tables@6.7.1/dist/js/tabulator.js#/tabulator.js
Source110:      https://cdn.jsdelivr.net/npm/visibilityjs@2.0.2/lib/visibility.core.js#/visibility.js
Source111:      https://cdn.jsdelivr.net/npm/prismjs@1.30.0/components/prism-core.js#/prism-core.js
Source112:      https://cdn.jsdelivr.net/npm/prismjs@1.30.0/components/prism-clike.js#/prism-clike.js
Source113:      https://cdn.jsdelivr.net/npm/prismjs@1.30.0/plugins/show-invisibles/prism-show-invisibles.js#/prism-show-invisibles.js
Source114:      https://cdn.jsdelivr.net/npm/tabulator-tables@6.7.1/dist/css/tabulator_bootstrap5.css#/tabulator_bootstrap5.css
Source115:      https://cdn.jsdelivr.net/npm/prismjs@1.30.0/themes/prism-okaidia.css#/prism-okaidia.css
Source116:      https://cdn.jsdelivr.net/npm/prismjs@1.30.0/plugins/show-invisibles/prism-show-invisibles.css#/prism-show-invisibles.css
Patch0:         rspamd-system-libraries.patch
Patch1:         rspamd-fedora-build-flags.patch
Patch2:         rspamd-test-source-data.patch
Patch3:         rspamd-crypto-policy.patch

BuildRequires:  gcc-c++
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  ragel
BuildRequires:  perl-interpreter
BuildRequires:  perl-generators
BuildRequires:  python3
BuildRequires:  uglify-js
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(libsodium)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(luajit)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(libzstd) >= 1.6.0
BuildRequires:  pkgconfig(libxxhash) >= 0.8.1
BuildRequires:  pkgconfig(simdutf) >= 5.6.3
BuildRequires:  fmt-devel >= 12.1.0
BuildRequires:  frozen-devel >= 1.0.1
BuildRequires:  expected-devel >= 1.0.1
BuildRequires:  doctest-devel >= 2.4.11
BuildRequires:  libstemmer-devel >= 2.0.0
BuildRequires:  vectorscan-devel
BuildRequires:  jemalloc-devel
BuildRequires:  openblas-devel
BuildRequires:  lapack-devel
BuildRequires:  elfutils-devel
BuildRequires:  systemd-rpm-macros
Requires:       ca-certificates
Requires:       logrotate
Requires:       libzstd%{?_isa} >= 1.6.0
Requires:       xxhash-libs%{?_isa} >= 0.8.1
Requires:       simdutf%{?_isa} >= 5.6.3
Requires:       fmt%{?_isa} >= 12.1.0
Requires:       libstemmer%{?_isa} >= 2.0.0
Recommends:     valkey
%{?systemd_requires}

# Rspamd-specific library forks and private source dependencies.
Provides:       bundled(aho-corasick)
Provides:       bundled(tinycdb) = 0.77
Provides:       bundled(hiredis) = 1.2.0
Provides:       bundled(libev) = 4.33
Provides:       bundled(lc-btrie)
Provides:       bundled(libottery)
Provides:       bundled(librdns)
Provides:       bundled(libucl)
Provides:       bundled(replxx)
Provides:       bundled(lua-argparse) = 0.7.1
Provides:       bundled(lua-fun)
Provides:       bundled(lua-lpeg) = 1.0
Provides:       bundled(lua-lupa)
Provides:       bundled(http-parser) = 2.2.0
Provides:       bundled(t1ha)
Provides:       bundled(uthash) = 1.9.8
Provides:       bundled(compact_enc_det)
Provides:       bundled(kann)
Provides:       bundled(fpconv)
Provides:       bundled(function2) = 4.1.0
Provides:       bundled(svector) = 1.0.2
Provides:       bundled(unordered_dense) = 4.4.0
Provides:       bundled(backward-cpp) = 1.6
Provides:       bundled(mum-hash)
Provides:       bundled(bootstrap) = 5.3.9
Provides:       bundled(popper.js) = 2.11.8
Provides:       bundled(codejar) = 5.0.0
Provides:       bundled(codejar-linenumbers) = 1.0.1
Provides:       bundled(d3) = 7.9.2
Provides:       bundled(d3evolution) = 2.1.0
Provides:       bundled(rspamd-d3pie) = 1.2.0
Provides:       bundled(nprogress) = 0.2.0
Provides:       bundled(prismjs) = 1.30.0
Provides:       bundled(requirejs) = 2.3.8
Provides:       bundled(tabulator) = 6.7.1
Provides:       bundled(visibilityjs) = 2.0.2

%description
Rspamd analyzes messages using statistical, reputation and content-based checks.
It includes a Milter-compatible proxy, command-line administration tools, Lua
modules and a web interface. Redis-compatible storage can be provided locally
by Valkey or by an existing server.

%prep
%autosetup -p1
(cd %{_sourcedir} && sha256sum -c %{SOURCE3})

# The 4.3.5 release tarball still identifies 4.3.4 as its release base.
sed -i 's/^set(RSPAMD_RELEASE_BASE "4\.3\.4")$/set(RSPAMD_RELEASE_BASE "%{version}")/' CMakeLists.txt

# Use system libraries rather than their bundled source copies.
rm -rf contrib/{fmt,simdutf,snowball,doctest,xxhash,zstd,frozen,expected}

# Install readable web assets from their corresponding upstream versions.
# Keep upstream-generated CSS to avoid importing the Node/Sass build stacks.
cp -p %{SOURCE100} interface/js/lib/bootstrap.bundle.min.js
cp -p %{SOURCE101} interface/css/bootstrap.min.css
cp -p %{SOURCE102} interface/js/lib/codejar.min.js
cp -p %{SOURCE103} interface/js/lib/codejar-linenumbers.min.js
cp -p %{SOURCE104} interface/js/lib/d3.min.js
cp -p %{SOURCE105} interface/js/lib/d3evolution.min.js
cp -p %{SOURCE106} interface/js/lib/d3pie.min.js
cp -p %{SOURCE107} interface/js/lib/nprogress.min.js
cp -p %{SOURCE108} interface/js/lib/require.min.js
cp -p %{SOURCE109} interface/js/lib/tabulator.min.js
cp -p %{SOURCE110} interface/js/lib/visibility.min.js
cp -p %{SOURCE114} interface/css/tabulator_bootstrap5.min.css
cat %{SOURCE111} %{SOURCE112} %{SOURCE113} > interface/js/lib/prism.js
cat %{SOURCE115} %{SOURCE116} > interface/css/prism.css
# Preserve upstream's RequireJS globals when using the readable ESM sources.
sed -i 's/^export { CodeJar };/window.CodeJar = CodeJar;/' interface/js/lib/codejar.min.js
sed -i 's/^export { withLineNumbers };/window.withLineNumbers = withLineNumbers;/' interface/js/lib/codejar-linenumbers.min.js
sed -i '/^\/\/# sourceMappingURL=/d' interface/js/lib/{codejar,codejar-linenumbers}.min.js

# Collect the bundled projects' own license texts without flattening filenames.
mkdir bundled-licenses
find contrib -type f \( -iname 'LICENSE*' -o -iname 'COPYING*' \) \
    -exec cp --parents '{}' bundled-licenses/ \;
cp -p %{SOURCE4} bundled-licenses/
cp -p %{SOURCE5} bundled-licenses/GPL-3.0.txt
cp -p /usr/share/licenses/expected-devel/COPYING bundled-licenses/CC0-1.0.txt
# These projects carry their license notices in source-file headers.
cp --parents contrib/uthash/uthash.h contrib/lc-btrie/btrie.h \
    contrib/libottery/ottery.c contrib/librdns/rdns.h contrib/libucl/ucl.h \
    contrib/cdb/cdb.h contrib/mumhash/mum.h bundled-licenses/
cp --parents src/libcryptobox/catena/LICENSE bundled-licenses/

%build
# Rebuild minified JavaScript and retain readable copies beside it.
for js in interface/js/lib/*.min.js; do
    cp -p "$js" "${js%.min.js}.js"
    uglifyjs "${js%.min.js}.js" --compress --mangle --comments '/^!|@license|Copyright/' -o "$js"
done
%cmake -G Ninja \
    -DCONFDIR=%{_sysconfdir}/rspamd \
    -DRUNDIR=%{_rundir}/rspamd \
    -DDBDIR=%{_sharedstatedir}/rspamd \
    -DLOGDIR=%{_localstatedir}/log/rspamd \
    -DSHAREDIR=%{_datadir}/rspamd \
    -DLIBDIR=%{_libdir}/rspamd \
    -DMANDIR=%{_mandir} \
    -DSYSTEMDDIR=%{_unitdir} \
    -DRSPAMD_USER=_rspamd -DRSPAMD_GROUP=_rspamd \
    -DWANT_SYSTEMD_UNITS=ON \
    -DSYSTEM_ZSTD=ON -DSYSTEM_XXHASH=ON -DSYSTEM_DOCTEST=ON \
    -DENABLE_LUAJIT=ON -DENABLE_HYPERSCAN=ON \
    -DENABLE_JEMALLOC=ON -DENABLE_BLAS=ON \
    -DENABLE_URL_INCLUDE=ON \
    -DNO_TARGET_VERSIONS=ON -DENABLE_OPTIMIZATION=OFF \
    -DLINKER_NAME=ld.bfd
%cmake_build

%install
%cmake_install
install -Dpm0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/rspamd.conf
install -Dpm0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/logrotate.d/rspamd
install -dm0750 %{buildroot}%{_sharedstatedir}/rspamd
install -dm0750 %{buildroot}%{_localstatedir}/log/rspamd
install -dm0755 %{buildroot}%{_sysconfdir}/rspamd/{local,override}.d

%check
export LUA_PATH="$PWD/lualib/?.lua;$PWD/lualib/?/?.lua;$PWD/lualib/?/init.lua;$PWD/contrib/lua-?/?.lua;;"
export LUALIBDIR="$PWD/lualib"
export RULESDIR="$PWD/rules"
export PLUGINSDIR="$PWD/src/plugins/lua"
%ctest

%post
%systemd_post rspamd.service

%preun
%systemd_preun rspamd.service

%postun
%systemd_postun_with_restart rspamd.service

%files
%license LICENSE.md bundled-licenses
%doc README.md
%{_bindir}/rspamd
%{_bindir}/rspamc
%{_bindir}/rspamadm
%{_bindir}/rspamd_stats
%{_bindir}/mapstats
%{_libdir}/rspamd/
%{_datadir}/rspamd/
%{_mandir}/man8/rspamd.8*
%{_mandir}/man1/rspamc.1*
%{_mandir}/man1/rspamadm.1*
%{_unitdir}/rspamd.service
%{_sysusersdir}/rspamd.conf
%dir %{_sysconfdir}/rspamd
%config(noreplace) %{_sysconfdir}/rspamd/*
%config(noreplace) %{_sysconfdir}/logrotate.d/rspamd
%attr(0750,_rspamd,_rspamd) %dir %{_sharedstatedir}/rspamd
%attr(0750,_rspamd,_rspamd) %dir %{_localstatedir}/log/rspamd

%changelog
* Fri Jan 01 2027 Thomas Deutschmann <whissi@whissi.de> - 4.3.5-1.whissi
- Update to 4.3.5
- Correct the release base so Rspamd reports a stable build

* Fri Dec 25 2026 Thomas Deutschmann <whissi@whissi.de> - 4.3.4-1.whissi
- Update to 4.3.4
- Require system libzstd 1.6.0 or later

* Fri Dec 11 2026 Thomas Deutschmann <whissi@whissi.de> - 4.3.3-1.whissi
- Update to 4.3.3

* Fri Dec 11 2026 Thomas Deutschmann <whissi@whissi.de> - 4.3.2-1.whissi
- Update to 4.3.2

* Mon Nov 30 2026 Thomas Deutschmann <whissi@whissi.de> - 4.3.1-1.whissi
- Initial package with system libraries, private bundled dependencies and upstream tests
