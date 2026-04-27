%bcond_with     32bit

Name:           libgpg-error
Version:        1.55
Release:        1%{?dist}
Summary:        Library for error values used by GnuPG components
Summary(ru):    Библиотека кодов ошибок для компонентов GnuPG

License:        LGPL-2.1-or-later AND (BSD-3-Clause OR LGPL-2.1-or-later) AND FSFULLR AND GPL-2.0-or-later
URL:            https://www.gnupg.org/ftp/gcrypt/libgpg-error/
Source0:        https://www.gnupg.org/ftp/gcrypt/libgpg-error/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

Requires:       glibc

%description
libgpg-error is a small library that defines common error values and error handling
functions used by GnuPG and related components. It standardizes error codes and
messages and provides a convenient interface to work with them.

%description -l ru
libgpg-error — небольшая библиотека, определяющая общие коды ошибок и функции
обработки ошибок, используемые GnuPG и связанными компонентами. Она стандартизирует
коды и сообщения ошибок и предоставляет удобный интерфейс для работы с ними.

%package devel
Summary:        Development files for the libgpg-error library
Summary(ru):    Файлы разработки для библиотеки libgpg-error
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains development files for libgpg-error, including header files
and pkg-config metadata. It is required for building applications that use this
library.

%description -l ru -n %{name}-devel
Подпакет содержит файлы разработки для libgpg-error, включая заголовочные файлы и
метаданные pkg-config. Необходим для сборки приложений, использующих эту библиотеку.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 \
    --enable-install-gpg-error-config
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 \
    --enable-install-gpg-error-config
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

rm -rf %{buildroot}%{_infodir}

%check
%make_build check

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_bindir}/gpg-error
%{_bindir}/yat2m
%attr(0755,root,root) %{_libdir}/libgpg-error.so.*
%{_mandir}/man1/*
%{_datadir}/locale/*/LC_MESSAGES/*

%files -n %{name}-devel
%{_bindir}/gpg-error-config
%{_bindir}/gpgrt-config
%{_includedir}/*
%{_libdir}/*.so
%exclude %{_libdir}/*.la
%{_libdir}/pkgconfig/gpg-error.pc
%{_datadir}/libgpg-error
%{_datadir}/aclocal/*
%{_datadir}/common-lisp/source/gpg-error

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 1.55-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
