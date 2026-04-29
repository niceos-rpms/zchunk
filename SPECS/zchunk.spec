Name:           zchunk
Version:        1.5.3
Release:        1%{?dist}
Summary:        zchunk library for creating and managing delta archives
Summary(ru):    zchunk — библиотека для создания и управления дельта-архивами

License:        BSD-2-Clause AND MIT
URL:            https://github.com/zchunk/zchunk
Source0:        https://github.com/zchunk/zchunk/archive/refs/tags/%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  curl-devel
BuildRequires:  meson
BuildRequires:  openssl-devel

Requires:       %{name}-libs = %{version}-%{release}

%description
zchunk is a file format designed for efficient distribution of large files by
splitting them into independently compressed chunks. It enables delta-style
updates and deduplication, reducing bandwidth usage for package managers and
update systems.

%description -l ru
zchunk — формат и инструменты для эффективного распространения больших файлов за
счёт разбиения на независимо сжатые блоки. Это позволяет делать «дельта»-обновления
и дедупликацию, уменьшая объём передаваемых данных в системах обновления и
пакетных менеджерах.

%package        libs
Summary:        Libraries for working with the zchunk format
Summary(ru):    Библиотеки для работы с форматом zchunk

%description -n %{name}-libs
Shared libraries for integrating zchunk support into other applications.

%description -l ru -n %{name}-libs
Разделяемые библиотеки для интеграции поддержки zchunk в другие приложения.

%package        devel
Summary:        Development files for the zchunk library
Summary(ru):    Файлы разработки для библиотеки zchunk
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-libs = %{version}-%{release}

%description -n %{name}-devel
Header files and development symlinks needed to build software against zchunk.

%description -l ru -n %{name}-devel
Заголовочные файлы и ссылки для разработки, необходимые для сборки программ,
использующих zchunk.

%prep
%autosetup

# RU: Удаляем встроенные реализации SHA для использования системных зависимостей.
# EN: Remove bundled SHA implementations to use system dependencies.
rm -rf src/lib/hash/sha*

%build
%meson \
    -D with-openssl=enabled \
    -D with-zstd=enabled
%meson_build

%install
%meson_install

install -d %{buildroot}%{_libexecdir}
install -m 0755 contrib/gen_xml_dictionary \
    %{buildroot}%{_libexecdir}/zck_gen_xml_dictionary

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md contrib
%doc zchunk_format.txt
%{_bindir}/unzck
%{_bindir}/zck*
%{_libexecdir}/zck_gen_xml_dictionary

%files -n %{name}-libs
%attr(0755,root,root) %{_libdir}/libzck.so.*

%files -n %{name}-devel
%{_libdir}/libzck.so
%{_includedir}/zck.h
%{_libdir}/pkgconfig/zck.pc
%{_mandir}/man1/*.gz

%changelog
* Thu Apr 30 2026 NiceOS Team <support@niceos.ru> - 1.5.3-1
- EN: - Update to version 1.5.3
- RU: - Обновление до версии 1.5.3


* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
