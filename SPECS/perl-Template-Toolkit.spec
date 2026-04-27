Name:           perl-Template-Toolkit
Version:        3.102
Release:        1%{?dist}
Summary:        Template processing system
Summary(ru):    Система обработки шаблонов

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            http://www.template-toolkit.org/
Source0:        https://cpan.metacpan.org/authors/id/T/TO/TODDR/Template-Toolkit-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Test::More)

Requires:       perl(Encode)
Requires:       perl(File::Temp)
Requires:       perl(HTML::Entities)
Requires:       perl(Image::Info)
Requires:       perl(Math::Trig)

Provides:       perl-Template-Toolkit-examples = %{version}-%{release}
Obsoletes:      perl-Template-Toolkit-examples < 2.22-1

%global __provides_exclude ^perl\\(bytes\\)
%{?perl_default_filter}

%description
The Template Toolkit is a collection of modules implementing a fast, flexible,
powerful and extensible template processing system. It is widely used for
generating dynamic web content, but can process any text-based documents.

%description -l ru
Template Toolkit — набор модулей, реализующих быструю, гибкую и расширяемую
систему обработки шаблонов. Чаще всего используется для генерации динамического
веб-контента, но подходит для обработки любых текстовых документов.

%prep
%autosetup -n Template-Toolkit-%{version}

find lib -type f -exec chmod -c -x {} +

# RU: Конвертация Changes в UTF-8.
# EN: Convert Changes to UTF-8.
iconv -f iso-8859-1 -t utf-8 -o Changes.utf8 Changes
mv -f Changes.utf8 Changes

%build
PERL_MM_USE_DEFAULT=1 \
CFLAGS="%{optflags}" \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    TT_DBI=n \
    TT_ACCEPT=y \
    NO_PERLLOCAL=1 \
    NO_PACKLIST=1

%make_build OPTIMIZE="%{optflags}"

%install
%make_install TT_PREFIX=%{buildroot}%{_datadir}/tt2

# RU: Удаляем buildroot из сгенерированного конфига.
# EN: Strip buildroot from generated config.
sed -i "s|%{buildroot}||g" %{buildroot}%{perl_vendorarch}/Template/Config.pm

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
make %{?_smp_mflags} test

%files -f %{name}.files
%doc Changes README.md TODO
%{_bindir}/tpage
%{_bindir}/ttree

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 3.102-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
