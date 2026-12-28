Project: 11-Bit Electromechanical Relay Computer

Copyright © 2026 Darcy Johnson

Licensed under CERN-OHL-S v2



CERN Open Hardware Licence Version 2 - Strongly Reciprocal





Preamble



CERN has developed this licence to promote collaboration among

hardware designers and to provide a legal tool which supports the

freedom to use, study, modify, share and distribute hardware designs

and products based on those designs. Version 2 of the CERN Open

Hardware Licence comes in three variants: CERN-OHL-P (permissive); and

two reciprocal licences: CERN-OHL-W (weakly reciprocal) and this

licence, CERN-OHL-S (strongly reciprocal).



The CERN-OHL-S is copyright CERN 2020. Anyone is welcome to use it, in

unmodified form only.



Use of this Licence does not imply any endorsement by CERN of any

Licensor or their designs nor does it imply any involvement by CERN in

their development.





1 Definitions



&#x20; 1.1 'Licence' means this CERN-OHL-S.



&#x20; 1.2 'Compatible Licence' means



&#x20;      a) any earlier version of the CERN Open Hardware licence, or



&#x20;      b) any version of the CERN-OHL-S, or



&#x20;      c) any licence which permits You to treat the Source to which

&#x20;         it applies as licensed under CERN-OHL-S provided that on

&#x20;         Conveyance of any such Source, or any associated Product You

&#x20;         treat the Source in question as being licensed under

&#x20;         CERN-OHL-S.



&#x20; 1.3 'Source' means information such as design materials or digital

&#x20;     code which can be applied to Make or test a Product or to

&#x20;     prepare a Product for use, Conveyance or sale, regardless of its

&#x20;     medium or how it is expressed. It may include Notices.



&#x20; 1.4 'Covered Source' means Source that is explicitly made available

&#x20;     under this Licence.



&#x20; 1.5 'Product' means any device, component, work or physical object,

&#x20;     whether in finished or intermediate form, arising from the use,

&#x20;     application or processing of Covered Source.



&#x20; 1.6 'Make' means to create or configure something, whether by

&#x20;     manufacture, assembly, compiling, loading or applying Covered

&#x20;     Source or another Product or otherwise.



&#x20; 1.7 'Available Component' means any part, sub-assembly, library or

&#x20;     code which:



&#x20;      a) is licensed to You as Complete Source under a Compatible

&#x20;         Licence; or



&#x20;      b) is available, at the time a Product or the Source containing

&#x20;         it is first Conveyed, to You and any other prospective

&#x20;         licensees



&#x20;           i) as a physical part with sufficient rights and

&#x20;              information (including any configuration and

&#x20;              programming files and information about its

&#x20;              characteristics and interfaces) to enable it either to

&#x20;              be Made itself, or to be sourced and used to Make the

&#x20;              Product; or

&#x20;          ii) as part of the normal distribution of a tool used to

&#x20;              design or Make the Product.



&#x20; 1.8 'Complete Source' means the set of all Source necessary to Make

&#x20;     a Product, in the preferred form for making modifications,

&#x20;     including necessary installation and interfacing information

&#x20;     both for the Product, and for any included Available Components.

&#x20;     If the format is proprietary, it must also be made available in

&#x20;     a format (if the proprietary tool can create it) which is

&#x20;     viewable with a tool available to potential licensees and

&#x20;     licensed under a licence approved by the Free Software

&#x20;     Foundation or the Open Source Initiative. Complete Source need

&#x20;     not include the Source of any Available Component, provided that

&#x20;     You include in the Complete Source sufficient information to

&#x20;     enable a recipient to Make or source and use the Available

&#x20;     Component to Make the Product.



&#x20; 1.9 'Source Location' means a location where a Licensor has placed

&#x20;     Covered Source, and which that Licensor reasonably believes will

&#x20;     remain easily accessible for at least three years for anyone to

&#x20;     obtain a digital copy.



&#x20;1.10 'Notice' means copyright, acknowledgement and trademark notices,

&#x20;     Source Location references, modification notices (subsection

&#x20;     3.3(b)) and all notices that refer to this Licence and to the

&#x20;     disclaimer of warranties that are included in the Covered

&#x20;     Source.



&#x20;1.11 'Licensee' or 'You' means any person exercising rights under

&#x20;     this Licence.



&#x20;1.12 'Licensor' means a natural or legal person who creates or

&#x20;     modifies Covered Source. A person may be a Licensee and a

&#x20;     Licensor at the same time.



&#x20;1.13 'Convey' means to communicate to the public or distribute.





2 Applicability



&#x20; 2.1 This Licence governs the use, copying, modification, Conveying

&#x20;     of Covered Source and Products, and the Making of Products. By

&#x20;     exercising any right granted under this Licence, You irrevocably

&#x20;     accept these terms and conditions.



&#x20; 2.2 This Licence is granted by the Licensor directly to You, and

&#x20;     shall apply worldwide and without limitation in time.



&#x20; 2.3 You shall not attempt to restrict by contract or otherwise the

&#x20;     rights granted under this Licence to other Licensees.



&#x20; 2.4 This Licence is not intended to restrict fair use, fair dealing,

&#x20;     or any other similar right.





3 Copying, Modifying and Conveying Covered Source



&#x20; 3.1 You may copy and Convey verbatim copies of Covered Source, in

&#x20;     any medium, provided You retain all Notices.



&#x20; 3.2 You may modify Covered Source, other than Notices, provided that

&#x20;     You irrevocably undertake to make that modified Covered Source

&#x20;     available from a Source Location should You Convey a Product in

&#x20;     circumstances where the recipient does not otherwise receive a

&#x20;     copy of the modified Covered Source. In each case subsection 3.3

&#x20;     shall apply.



&#x20;     You may only delete Notices if they are no longer applicable to

&#x20;     the corresponding Covered Source as modified by You and You may

&#x20;     add additional Notices applicable to Your modifications.

&#x20;     Including Covered Source in a larger work is modifying the

&#x20;     Covered Source, and the larger work becomes modified Covered

&#x20;     Source.



&#x20; 3.3 You may Convey modified Covered Source (with the effect that You

&#x20;     shall also become a Licensor) provided that You:



&#x20;      a) retain Notices as required in subsection 3.2;



&#x20;      b) add a Notice to the modified Covered Source stating that You

&#x20;         have modified it, with the date and brief description of how

&#x20;         You have modified it;



&#x20;      c) add a Source Location Notice for the modified Covered Source

&#x20;         if You Convey in circumstances where the recipient does not

&#x20;         otherwise receive a copy of the modified Covered Source; and



&#x20;      d) license the modified Covered Source under the terms and

&#x20;         conditions of this Licence (or, as set out in subsection

&#x20;         8.3, a later version, if permitted by the licence of the

&#x20;         original Covered Source). Such modified Covered Source must

&#x20;         be licensed as a whole, but excluding Available Components

&#x20;         contained in it, which remain licensed under their own

&#x20;         applicable licences.





4 Making and Conveying Products



You may Make Products, and/or Convey them, provided that You either

provide each recipient with a copy of the Complete Source or ensure

that each recipient is notified of the Source Location of the Complete

Source. That Complete Source is Covered Source, and You must

accordingly satisfy Your obligations set out in subsection 3.3. If

specified in a Notice, the Product must visibly and securely display

the Source Location on it or its packaging or documentation in the

manner specified in that Notice.





5 Research and Development



You may Convey Covered Source, modified Covered Source or Products to

a legal entity carrying out development, testing or quality assurance

work on Your behalf provided that the work is performed on terms which

prevent the entity from both using the Source or Products for its own

internal purposes and Conveying the Source or Products or any

modifications to them to any person other than You. Any modifications

made by the entity shall be deemed to be made by You pursuant to

subsection 3.2.





6 DISCLAIMER AND LIABILITY



&#x20; 6.1 DISCLAIMER OF WARRANTY -- The Covered Source and any Products

&#x20;     are provided 'as is' and any express or implied warranties,

&#x20;     including, but not limited to, implied warranties of

&#x20;     merchantability, of satisfactory quality, non-infringement of

&#x20;     third party rights, and fitness for a particular purpose or use

&#x20;     are disclaimed in respect of any Source or Product to the

&#x20;     maximum extent permitted by law. The Licensor makes no

&#x20;     representation that any Source or Product does not or will not

&#x20;     infringe any patent, copyright, trade secret or other

&#x20;     proprietary right. The entire risk as to the use, quality, and

&#x20;     performance of any Source or Product shall be with You and not

&#x20;     the Licensor. This disclaimer of warranty is an essential part

&#x20;     of this Licence and a condition for the grant of any rights

&#x20;     granted under this Licence.



&#x20; 6.2 EXCLUSION AND LIMITATION OF LIABILITY -- The Licensor shall, to

&#x20;     the maximum extent permitted by law, have no liability for

&#x20;     direct, indirect, special, incidental, consequential, exemplary,

&#x20;     punitive or other damages of any character including, without

&#x20;     limitation, procurement of substitute goods or services, loss of

&#x20;     use, data or profits, or business interruption, however caused

&#x20;     and on any theory of contract, warranty, tort (including

&#x20;     negligence), product liability or otherwise, arising in any way

&#x20;     in relation to the Covered Source, modified Covered Source

&#x20;     and/or the Making or Conveyance of a Product, even if advised of

&#x20;     the possibility of such damages, and You shall hold the

&#x20;     Licensor(s) free and harmless from any liability, costs,

&#x20;     damages, fees and expenses, including claims by third parties,

&#x20;     in relation to such use.





7 Patents



&#x20; 7.1 Subject to the terms and conditions of this Licence, each

&#x20;     Licensor hereby grants to You a perpetual, worldwide,

&#x20;     non-exclusive, no-charge, royalty-free, irrevocable (except as

&#x20;     stated in subsections 7.2 and 8.4) patent licence to Make, have

&#x20;     Made, use, offer to sell, sell, import, and otherwise transfer

&#x20;     the Covered Source and Products, where such licence applies only

&#x20;     to those patent claims licensable by such Licensor that are

&#x20;     necessarily infringed by exercising rights under the Covered

&#x20;     Source as Conveyed by that Licensor.



&#x20; 7.2 If You institute patent litigation against any entity (including

&#x20;     a cross-claim or counterclaim in a lawsuit) alleging that the

&#x20;     Covered Source or a Product constitutes direct or contributory

&#x20;     patent infringement, or You seek any declaration that a patent

&#x20;     licensed to You under this Licence is invalid or unenforceable

&#x20;     then any rights granted to You under this Licence shall

&#x20;     terminate as of the date such process is initiated.





8 General



&#x20; 8.1 If any provisions of this Licence are or subsequently become

&#x20;     invalid or unenforceable for any reason, the remaining

&#x20;     provisions shall remain effective.



&#x20; 8.2 You shall not use any of the name (including acronyms and

&#x20;     abbreviations), image, or logo by which the Licensor or CERN is

&#x20;     known, except where needed to comply with section 3, or where

&#x20;     the use is otherwise allowed by law. Any such permitted use

&#x20;     shall be factual and shall not be made so as to suggest any kind

&#x20;     of endorsement or implication of involvement by the Licensor or

&#x20;     its personnel.



&#x20; 8.3 CERN may publish updated versions and variants of this Licence

&#x20;     which it considers to be in the spirit of this version, but may

&#x20;     differ in detail to address new problems or concerns. New

&#x20;     versions will be published with a unique version number and a

&#x20;     variant identifier specifying the variant. If the Licensor has

&#x20;     specified that a given variant applies to the Covered Source

&#x20;     without specifying a version, You may treat that Covered Source

&#x20;     as being released under any version of the CERN-OHL with that

&#x20;     variant. If no variant is specified, the Covered Source shall be

&#x20;     treated as being released under CERN-OHL-S. The Licensor may

&#x20;     also specify that the Covered Source is subject to a specific

&#x20;     version of the CERN-OHL or any later version in which case You

&#x20;     may apply this or any later version of CERN-OHL with the same

&#x20;     variant identifier published by CERN.



&#x20; 8.4 This Licence shall terminate with immediate effect if You fail

&#x20;     to comply with any of its terms and conditions.



&#x20; 8.5 However, if You cease all breaches of this Licence, then Your

&#x20;     Licence from any Licensor is reinstated unless such Licensor has

&#x20;     terminated this Licence by giving You, while You remain in

&#x20;     breach, a notice specifying the breach and requiring You to cure

&#x20;     it within 30 days, and You have failed to come into compliance

&#x20;     in all material respects by the end of the 30 day period. Should

&#x20;     You repeat the breach after receipt of a cure notice and

&#x20;     subsequent reinstatement, this Licence will terminate

&#x20;     immediately and permanently. Section 6 shall continue to apply

&#x20;     after any termination.



&#x20; 8.6 This Licence shall not be enforceable except by a Licensor

&#x20;     acting as such, and third party beneficiary rights are

&#x20;     specifically excluded.

