%global tl_name sistyle
%global tl_revision 79618

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.3a
Release:	%{tl_revision}.1
Summary:	Package to typeset SI units, numbers and angles
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/sistyle
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/sistyle.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/sistyle.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/sistyle.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package typesets SI units, numbers and angles according to the ISO
requirements. Care is taken with font setup and requirements, and
language customisation is available. Note that this package is (in
principle) superseded by siunitx; sistyle has maintenance-only support,
now.

